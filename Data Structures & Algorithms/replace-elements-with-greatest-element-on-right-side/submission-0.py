class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        if not arr:
            return 0

        max_so_far = -1

        for i in range(len(arr) - 1, -1, -1):
            current = arr[i]
            arr[i] = max_so_far
            max_so_far = max(max_so_far, current)

        return arr
  