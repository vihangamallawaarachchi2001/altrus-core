from altrus.core.intent.intent import Intent, IntentPriority
from altrus.core.intent.intent_engine import IntentEngine
from altrus.core.intent.rules import PriorityBasedResolver

from altrus.core.fault.fault_engine import FaultEngine
from altrus.core.fault.detectors import HeartbeatDetector
from altrus.core.fault.recovery import RestartModuleStrategy

from altrus.core.ledger.blockchain import BlockchainLedger
from altrus.core.ledger.verifier import LedgerVerifier


def run_demo():
    print("\n--- ALTRUS DEMO START ---\n")

    # Intent Engine
    intent_engine = IntentEngine(PriorityBasedResolver())
    ledger = BlockchainLedger()

    intent_engine.submit_intent(
        Intent("MOVE_FORWARD", "ML_MODEL", IntentPriority.MEDIUM)
    )
    intent_engine.submit_intent(
        Intent("STOP", "EMERGENCY_BUTTON", IntentPriority.CRITICAL)
    )

    resolved_intent = intent_engine.process()
    print(f"Resolved Intent: {resolved_intent.name}")

    ledger.add_block({
        "type": "INTENT",
        "value": resolved_intent.name
    })

    # Fault Engine
    heartbeat = HeartbeatDetector(timeout_seconds=0)
    fault_engine = FaultEngine(
        detectors=[heartbeat],
        recovery_strategy=RestartModuleStrategy()
    )

    state = fault_engine.evaluate()
    ledger.add_block({
        "type": "FAULT",
        "state": state.value
    })

    # Verify Ledger
    valid = LedgerVerifier.verify(ledger)
    print(f"Ledger integrity valid: {valid}")

    print("\n--- ALTRUS DEMO END ---\n")


if __name__ == "__main__":
    run_demo()
