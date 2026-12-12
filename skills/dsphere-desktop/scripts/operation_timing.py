"""Local, content-free client timing. No transport, retries, or effect claims."""
import math
import time


class OperationTiming:
    """Measure serial client calls without retaining arguments/results/exceptions.

    Wrap the actual synchronous transport call, not a later result-file read.
    Gaps include caller reasoning, inspection and scheduling, not just model time.
    The clock is injectable for hermetic tests. Never share across concurrent calls.
    """
    PHASES = frozenset({'action', 'observation', 'lifecycle', 'metadata'})

    def __init__(self, clock=time.perf_counter):
        self._clock = clock
        self._previous_end = None
        self._active = False
        self._count = 0
        self.last = None

    def call(self, phase, invoke):
        if phase not in self.PHASES:
            raise ValueError('TIMING_PHASE_INVALID')
        if self._active:
            raise RuntimeError('TIMING_SERIAL_ONLY')
        start = self._clock()
        if not math.isfinite(start) or (self._previous_end is not None and start < self._previous_end):
            raise ValueError('TIMING_CLOCK_INVALID')
        gap = None if self._previous_end is None else (start - self._previous_end) * 1000
        self._active = True
        returned = False
        try:
            result = invoke()
            returned = True
            return result
        finally:
            end = self._clock()
            self._active = False
            self._count += 1
            valid = math.isfinite(end) and end >= start
            self.last = {
                'sequence': self._count, 'phase': phase,
                'callMs': (end - start) * 1000 if valid else None,
                'gapBeforeMs': gap,
                'transportReturned': returned,
                'clockValid': valid,
            }
            self._previous_end = end if valid else None
