class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False

        count = Counter(hand)

        for n in sorted(count):
            if count[n]:
                need = count[n]
                for i in range(groupSize):
                    if count[n + i] < need:
                        return False
                    count[n + i] -= need
        return True