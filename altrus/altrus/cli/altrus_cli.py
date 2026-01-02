import argparse
from altrus.core.intent.intent import Intent, IntentPriority
from altrus.core.intent.intent_engine import IntentEngine
from altrus.core.intent.rules import PriorityBasedResolver
from altrus.core.fault.fault_engine import FaultEngine
from altrus.core.fault.detectors import HeartbeatDetector
from altrus.core.fault.recovery import RestartModuleStrategy
from altrus.core.ledger.blockchain import BlockchainLedger


def main():
    parser = argparse.ArgumentParser(description="Altrus Middleware CLI")
    parser.add_argument("--intent", help="Submit an intent")
    parser.add_argument("--priority", default="MEDIUM")
    args = parser.parse_args()

    # Setup engines
    intent_engine = IntentEngine(PriorityBasedResolver())
    ledger = BlockchainLedger()

    if args.intent:
        intent = Intent(
            name=args.intent,
            source="CLI",
            priority=IntentPriority[args.priority.upper()]
        )
        intent_engine.submit_intent(intent)
        resolved = intent_engine.process()

        ledger.add_block({
            "type": "INTENT",
            "intent": resolved.name,
            "priority": resolved.priority.name
        })

        print(f"[Intent Engine] Executed intent: {resolved.name}")


if __name__ == "__main__":
    main()
