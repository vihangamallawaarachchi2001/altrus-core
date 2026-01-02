from .blockchain import BlockchainLedger


class LedgerVerifier:
    """
    Verifies integrity of the blockchain ledger.
    """

    @staticmethod
    def verify(ledger: BlockchainLedger) -> bool:
        chain = ledger.get_chain()

        for i in range(1, len(chain)):
            current = chain[i]
            previous = chain[i - 1]

            if current.previous_hash != previous.hash:
                return False

            if current.hash != current.compute_hash():
                return False

        return True
