import random
class Solution:

    def __init__(self) -> None:
        self.reference_map = {}

    def encode(self, strs: List[str]) -> str:
        reference_number = str(random.randint(0, 100000))
        self.reference_map[reference_number] = strs
        return reference_number

    def decode(self, s: str) -> List[str]:
        return self.reference_map.get(s, [])
