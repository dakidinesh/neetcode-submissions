class Solution:
    def combinationSum2(
        self, candidates: List[int], target: int
    ) -> List[List[int]]:
        candidates.sort()
        res = []
        n = len(candidates)

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            if total > target or i == n:
                return
            if i > 0 and candidates[i] == candidates[i - 1] and not cur:
                return dfs(i + 1, cur, total)

            cur.append(candidates[i])
            dfs(i + 1, cur, total + candidates[i])
            cur.pop()
            j = i + 1
            while j < n and candidates[j] == candidates[i]:
                j += 1
            dfs(j, cur, total)

        dfs(0, [], 0)
        return res