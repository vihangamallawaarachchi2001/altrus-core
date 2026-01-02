from typing import List
from .state_machine import FaultState
from .detectors import FaultDetector
from .recovery import RecoveryStrategy


class FaultEngine:
    """
    Monitors system health and performs fault recovery.
    """

    def __init__(
        self,
        detectors: List[FaultDetector],
        recovery_strategy: RecoveryStrategy
    ):
        self.detectors = detectors
        self.recovery_strategy = recovery_strategy
        self.state = FaultState.NORMAL

    def evaluate(self) -> FaultState:
        fault_detected = any(detector.check() for detector in self.detectors)

        if fault_detected and self.state != FaultState.FAILED:
            self.state = FaultState.FAILED
            self.recovery_strategy.execute()
            self.state = FaultState.RECOVERING

        elif not fault_detected:
            self.state = FaultState.NORMAL

        return self.state
