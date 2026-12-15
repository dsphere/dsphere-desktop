"""Bounded candidate actions through an already-approved connection.

Every input uses new evidence and an explicit postcondition.
"""
import time
import uuid
import copy
from operation_timing import OperationTiming


def _control(payload, selector):
    evidence = payload['evidence']
    if (evidence.get('foregroundKnown') is False or evidence.get('elementsTruncated')
            or evidence.get('complete') is False
            or evidence.get('accessibility', {}).get('complete') is False):
        return None
    matches = [e for e in evidence.get('elements', [])
               if e.get('role') == selector['role'] and e.get('label') == selector['label']]
    if len(matches) != 1 or matches[0].get('labelTruncated') or matches[0].get('valueTruncated'):
        return None
    return matches[0]


def _matches(control, expect):
    return all(type(control.get(k)) is type(v) and control[k] == v for k, v in expect.items())


def _validate(steps):
    if not isinstance(steps, list) or not 1 <= len(steps) <= 20:
        raise ValueError('BATCH_STEPS_INVALID')
    for step in steps:
        if not isinstance(step, dict) or set(step) != {'selector', 'action', 'expect', 'text'}:
            raise ValueError('BATCH_STEP_INVALID')
        selector = step['selector']
        if (not isinstance(selector, dict) or set(selector) != {'role', 'label'}
                or any(not isinstance(v, str) or not v or len(v) > 1024 for v in selector.values())):
            raise ValueError('BATCH_SELECTOR_INVALID')
        expect = step['expect']
        if (not isinstance(expect, dict) or not expect or not set(expect) <= {'value', 'selected'}
                or ('value' in expect and not isinstance(expect['value'], str))
                or ('selected' in expect and type(expect['selected']) is not bool)):
            raise ValueError('BATCH_EXPECTATION_INVALID')
        if step['action'] == 'type':
            text = step['text']
            if (not isinstance(text, str) or not text or '\0' in text
                    or len(text.encode('utf-8')) > 4096 or expect.get('value') != text):
                raise ValueError('BATCH_TEXT_INVALID')
        elif step['action'] != 'click' or step['text'] is not None:
            raise ValueError('BATCH_ACTION_INVALID')


def run_checked_actions(state, target, steps, invoke, *, budget_seconds=30, clock=time.perf_counter):
    """Run once using ClientState and a bound synchronous transport.

    invoke(method, params, operation_id) returns (decoded envelope, whole MCP
    response), as the native test Harness.tool does. It must impose its normal
    per-call timeout. The budget stops dispatch between calls; it cannot cancel
    an in-flight transport. No session is opened or authority inferred here.

    A failed run invalidates cached evidence. Its last readback remains returned
    for inspection only. Never restart the batch automatically after a failure.
    """
    steps = copy.deepcopy(steps)
    _validate(steps)
    if type(budget_seconds) not in (int, float) or not 0 < budget_seconds <= 60:
        raise ValueError('BATCH_BUDGET_INVALID')
    timing = OperationTiming(clock)
    started = clock()
    measurements = []
    completed = 0
    last_readback = None
    last_operation = None

    def finish(code):
        if code != 'BATCH_COMPLETED':
            state.invalidate_evidence()
        return {'code': code, 'completed': completed, 'total': len(steps),
                'timings': measurements, 'lastReadback': last_readback,
                'lastOperationId': last_operation}

    try:
        readback = state.capabilities().get('actionReadback', {})
        for step in steps:
            if clock() - started >= budget_seconds:
                return finish('BATCH_BUDGET_EXPIRED')
            _, payload = state.peek()
            if payload['target'] != target:
                return finish('BATCH_TARGET_MISMATCH')
            control = _control(payload, step['selector'])
            if not control or control.get('enabled') is not True or not control.get('candidate'):
                return finish('BATCH_CONTROL_UNAVAILABLE')
            if step['action'] == 'type' and 'set_value' not in control.get('actions', []):
                return finish('BATCH_ACTION_UNSUPPORTED')
            # An already-satisfied state cannot prove this action's effect.
            if _matches(control, step['expect']):
                return finish('BATCH_EFFECT_ALREADY_PRESENT')
            mode = 'controls' if payload['evidence'].get('route') == 'controls' else 'visual'
            combined = (type(readback.get('version')) is int and readback['version'] == 1
                        and 'act' in readback.get('methods', [])
                        and mode in readback.get('modes', []))
            state.take_for_action()
            params = {'observationId': payload['observationId'], 'candidate': control['candidate'],
                      'action': step['action']}
            if step['action'] == 'type':
                params['text'] = step['text']
            if combined:
                params['readback'] = mode
            last_operation = uuid.uuid4().hex
            ticket = state.begin_read(target)
            receipt, fresh = timing.call('action', lambda: invoke('act', params, last_operation))
            measurements.append(dict(timing.last, includesObservation=combined))
            result = receipt.get('result', {})
            if (receipt.get('ok') is not True or result.get('dispatched') is False
                    or result.get('state') not in ('verified', 'delivered-unverified')
                    or result.get('operationId', last_operation) != last_operation):
                # No more input, even if a later human inspection finds success.
                return finish('BATCH_ACTION_STOPPED')
            if clock() - started >= budget_seconds:
                return finish('BATCH_BUDGET_EXPIRED')
            if combined:
                if result.get('operationId') != last_operation or result.get('readback', {}).get('ok') is not True:
                    return finish('BATCH_READBACK_FAILED')
            else:
                query = {'target': target}
                if mode == 'controls':
                    query['purpose'] = mode
                _, fresh = timing.call('observation', lambda: invoke('observe', query, None))
                measurements.append(dict(timing.last))
                if clock() - started >= budget_seconds:
                    return finish('BATCH_BUDGET_EXPIRED')
            last_readback, after = state.accept_read(
                ticket, fresh, mode=mode, previous=payload['observationId'],
                operation=last_operation if combined else None)
            observed = _control(after, step['selector'])
            if (after['evidence'].get('sameForeground') is False or not observed
                    or not _matches(observed, step['expect'])):
                return finish('BATCH_EFFECT_NOT_CONFIRMED')
            completed += 1
        return finish('BATCH_COMPLETED')
    except Exception:
        # A transport/protocol failure may follow input delivery. Preserve the
        # original error for the caller; remove any reusable precondition.
        state.invalidate_evidence()
        raise
