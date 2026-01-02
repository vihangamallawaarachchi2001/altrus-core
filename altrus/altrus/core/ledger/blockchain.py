from typing import List, Dict, Any
from .block import Block


class BlockchainLedger:
    """
    Simple append-only blockchain ledger.
    """

    def __init__(self):
        self.chain: List[Block] = []
        self._create_genesis_block()

    def _create_genesis_block(self):
        genesis_block = Block(
            index=0,
            previous_hash="0",
            data={"event": "GENESIS"}
        )
        self.chain.append(genesis_block)

    def add_block(self, data: Dict[str, Any]) -> Block:
        last_block = self.chain[-1]
        new_block = Block(
            index=len(self.chain),
            previous_hash=last_block.hash,
            data=data
        )
        self.chain.append(new_block)
        return new_block

    def get_chain(self) -> List[Block]:
        return self.chain
