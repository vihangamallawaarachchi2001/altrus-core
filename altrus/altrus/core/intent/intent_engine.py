from typing import List, Optional
from .intent import Intent
from .interfaces import IntentResolver


class IntentEngine:
    """
    Core engine responsible for intent arbitration and dispatch.
    """

    def __init__(self, resolver: IntentResolver):
        self._resolver = resolver
        self._intent_buffer: List[Intent] = []

    def submit_intent(self, intent: Intent) -> None:
        """
        Submit a new intent to the engine.
        """
        self._intent_buffer.append(intent)

    def process(self) -> Optional[Intent]:
        """
        Resolve current intents and return the selected intent.
        """
        if not self._intent_buffer:
            return None

        selected_intent = self._resolver.resolve(self._intent_buffer)
        self._intent_buffer.clear()
        return selected_intent
