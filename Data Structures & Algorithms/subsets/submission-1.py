class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        for num in nums:
            newsets = []

            for subset in res:
                newsets.append(subset+[num])

            res.extend(newsets)

        return res