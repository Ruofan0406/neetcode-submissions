class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def isPalindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False

                left += 1
                right -= 1

            return True

        def dfs(start):
            if start == len(s):
                res.append(path.copy())
                return

            for i in range(start, len(s)):
                if isPalindrome(start, i):
                    path.append(s[start: i+1])

                    dfs(i+1)

                    path.pop()

        dfs(0)

        return res