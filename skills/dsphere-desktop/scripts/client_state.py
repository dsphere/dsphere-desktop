"""Volatile external-client bookkeeping; no transport, input or authority cache."""
import copy
import json


def _identity(value):
    if not isinstance(value, str) or not value or len(value) > 1024:
        raise ValueError('CLIENT_IDENTITY_INVALID')
    return value


class ClientState:
    """One selected runtime/connection and one complete observation at a time.

    The caller must invalidate on transport failure, disconnect, selection or
    external UI/lifecycle changes. Server admission/freshness remains decisive.
    A ticket correlates a *whole* MCP response to its request; it is not a grant.
    This class is intentionally serial and must not be shared by concurrent tasks.
    """
    def __init__(self):
        self._serial = 0
        self.disconnect()

    def disconnect(self):
        self._binding = None
        self._catalog = None
        self._session = None
        self._targets = ()
        self.invalidate_evidence()

    def invalidate_evidence(self):
        self._serial += 1
        self._pending = None
        self._latest = None

    def update_runtime(self, status, *, connection, connector_version):
        """Use a fresh status after connect/identity change; return catalog needed.

        Only stable identity is retained. Dynamic permission, entitlement,
        readiness and consent fields are deliberately never cached here.
        """
        try:
            if status.get('runtimeState') != 'connected':
                raise ValueError('CLIENT_RUNTIME_UNAVAILABLE')
            binding = tuple(_identity(v) for v in
                            (connection, connector_version, status['version'], status['instance'], status['generation']))
        except (KeyError, TypeError, AttributeError, ValueError):
            self.disconnect()
            raise ValueError('CLIENT_RUNTIME_UNAVAILABLE') from None
        if binding != self._binding:
            self.disconnect()
            self._binding = binding
        return self._catalog is None

    def set_capabilities(self, catalog):
        if self._binding is None:
            raise RuntimeError('CLIENT_DISCONNECTED')
        if not isinstance(catalog, dict) or type(catalog.get('protocolVersion')) is not int or catalog['protocolVersion'] != 1:
            self.disconnect()
            raise ValueError('CLIENT_PROTOCOL_UNSUPPORTED')
        self._catalog = copy.deepcopy(catalog)

    def capabilities(self):
        if self._catalog is None:
            raise RuntimeError('CLIENT_CAPABILITIES_REQUIRED')
        return copy.deepcopy(self._catalog)

    def bind_session(self, result):
        self.invalidate_evidence()
        self._session = None
        self._targets = ()
        if self._binding is None:
            raise RuntimeError('CLIENT_DISCONNECTED')
        try:
            if result['generation'] != self._binding[-1]:
                raise ValueError('CLIENT_SESSION_INVALID')
            session = _identity(result['sessionId'])
            targets = result['targets']
            if not isinstance(targets, list) or not targets or len(targets) > 256:
                raise ValueError('CLIENT_SESSION_INVALID')
            self._targets = tuple(_identity(t) for t in targets)
            self._session = session
        except (KeyError, TypeError, ValueError):
            self._targets = ()
            raise ValueError('CLIENT_SESSION_INVALID') from None

    def begin_read(self, target):
        self.invalidate_evidence()
        if self._binding is None or self._session is None or target not in self._targets:
            raise RuntimeError('CLIENT_TARGET_UNBOUND')
        self._pending = (self._binding, self._session, target, self._serial)
        return self._pending

    def accept_read(self, ticket, wire, *, mode='visual', operation=None, previous=None):
        """Keep the whole response. An inline observation belongs to exactly one action."""
        if ticket is None or ticket != self._pending:
            raise RuntimeError('CLIENT_RESPONSE_STALE')
        self._pending = None
        self._latest = None
        try:
            if wire.get('isError') is not False:
                raise ValueError('CLIENT_OBSERVATION_INVALID')
            content = wire['content']
            expected = ['image', 'text'] if mode == 'visual' else ['text']
            if mode not in ('visual', 'controls') or sorted(c['type'] for c in content) != expected:
                raise ValueError('CLIENT_OBSERVATION_INVALID')
            envelope = json.loads(next(c['text'] for c in content if c['type'] == 'text'))
            if envelope.get('ok') is not True:
                raise ValueError('CLIENT_OBSERVATION_INVALID')
            result = envelope['result']
            if operation is not None:
                if (result['operationId'] != _identity(operation)
                        or result['state'] not in ('verified', 'delivered-unverified')
                        or result.get('dispatched') is False
                        or result['readback'].get('ok') is not True):
                    raise ValueError('CLIENT_OBSERVATION_INVALID')
                result = result['readback']['result']
                _identity(previous)
                if result['evidence'].get('sameForeground') is not True:
                    raise ValueError('CLIENT_OBSERVATION_INVALID')
            if _identity(result['observationId']) == previous:
                raise ValueError('CLIENT_OBSERVATION_INVALID')
            if result['target'] != ticket[2] or not isinstance(result['evidence'], dict):
                raise ValueError('CLIENT_OBSERVATION_INVALID')
            evidence = result['evidence']
            if 'image' in evidence:
                raise ValueError('CLIENT_OBSERVATION_INVALID')
            if mode == 'controls':
                if (evidence.get('route') != 'controls' or not isinstance(evidence.get('elements'), list)
                        or evidence.get('screenshotAvailable') is True):
                    raise ValueError('CLIENT_OBSERVATION_INVALID')
            else:
                image = next(c for c in content if c['type'] == 'image')
                if (evidence.get('route') is not None or image.get('mimeType') != 'image/png'
                        or not isinstance(image.get('data'), str) or not image['data']):
                    raise ValueError('CLIENT_OBSERVATION_INVALID')
        except (KeyError, TypeError, AttributeError, ValueError, StopIteration):
            raise ValueError('CLIENT_OBSERVATION_INVALID') from None
        self._latest = copy.deepcopy((wire, result))
        return self.peek()

    def peek(self):
        """Latest whole response and decoded payload, still subject to server validation."""
        if self._latest is None:
            raise RuntimeError('CLIENT_OBSERVATION_REQUIRED')
        return copy.deepcopy(self._latest)

    def take_for_action(self):
        """Consume before calling act, even if that call later fails or is uncertain."""
        evidence = self.peek()
        self.invalidate_evidence()
        return evidence
