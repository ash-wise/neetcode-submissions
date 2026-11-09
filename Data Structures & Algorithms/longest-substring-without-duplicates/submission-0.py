class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()

        left = 0

        best = 0

        for i in s:
            while i in seen:
                seen.remove(s[left])
                left += 1
            seen.add(i)
            if best < len(seen):
                best = len(seen)
        return best
