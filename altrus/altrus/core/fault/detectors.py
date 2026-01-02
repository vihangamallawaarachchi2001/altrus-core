from abc import ABC, abstractmethod
import time


class FaultDetector(ABC):
    """
    Base class for all fault detectors.
    """

    @abstractmethod
    def check(self) -> bool:
        """
        Returns True if fault is detected.
        """
        pass


class HeartbeatDetector(FaultDetector):
    """
    Detects module failure based on heartbeat timeout.
    """

    def __init__(self, timeout_seconds: int = 5):
        self.timeout_seconds = timeout_seconds
        self.last_heartbeat = time.time()

    def heartbeat(self):
        self.last_heartbeat = time.time()

    def check(self) -> bool:
        return (time.time() - self.last_heartbeat) > self.timeout_seconds
