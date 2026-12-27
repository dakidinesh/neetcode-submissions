class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxf = max(count.values())
        maxCount = sum(1 for v in count.values() if v == maxf)
        time = (maxf - 1) * (n + 1) + maxCount
        return max(len(tasks), time)
