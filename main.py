# from typing import List
# import math

# class Solution:
#     def subsequencePairCount(self, nums: List[int]) -> int:
#         MOD = 10**9 + 7
#         n = len(nums)
#         ans = 0

#         def dfs(i, A, B):
#             nonlocal ans

#             if i == n:
#                 if A and B:
#                     if math.gcd(*A) == math.gcd(*B):
#                         ans = (ans + 1) % MOD
#                 return

#             # Put nums[i] in A
#             A.append(nums[i])
#             dfs(i + 1, A, B)
#             A.pop()

#             # Put nums[i] in B
#             B.append(nums[i])
#             dfs(i + 1, A, B)
#             B.pop()

#             # Skip nums[i]
#             dfs(i + 1, A, B)

#         dfs(0, [], [])
#         return ans

class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)

        @lru_cache(None)
        def solve(idx, g1, g2):
            if idx == n:
                return 1 if g1 != 0 and g1 == g2 else 0

            # Ignore current element
            ans = solve(idx + 1, g1, g2)

            # Put in seq1
            ng1 = nums[idx] if g1 == 0 else gcd(g1, nums[idx])
            ans = (ans + solve(idx + 1, ng1, g2)) % MOD

            # Put in seq2
            ng2 = nums[idx] if g2 == 0 else gcd(g2, nums[idx])
            ans = (ans + solve(idx + 1, g1, ng2)) % MOD

            return ans

        return solve(0, 0, 0)
