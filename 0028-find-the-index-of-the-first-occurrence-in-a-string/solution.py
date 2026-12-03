class Solution:

  def strStr(self, haystack: str, needle: str) -> int:
    n, m = len(haystack), len(needle)
    if m > n:
      return -1

    for l in range(n - m + 1):
      matched = True
      for j in range(m):
        if haystack[l + j] != needle[j]:
          matched = False
          break
      if matched:
        return l

    return -1
