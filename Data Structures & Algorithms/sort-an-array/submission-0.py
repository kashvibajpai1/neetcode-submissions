from typing import List

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_sort(lo, hi):          # sorts the half-open range [lo, hi)
            if hi - lo <= 1:             # 0 or 1 element is already sorted
                return
            mid = (lo + hi) // 2
            merge_sort(lo, mid)
            merge_sort(mid, hi)
            merge(lo, mid, hi)

        def merge(lo, mid, hi):
            left  = nums[lo:mid]         # slicing is fine — it's not a *sort* function
            right = nums[mid:hi]
            i = j = 0
            k = lo
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:  # <= keeps it stable
                    nums[k] = left[i]; i += 1
                else:
                    nums[k] = right[j]; j += 1
                k += 1
            while i < len(left):         # drain leftovers
                nums[k] = left[i]; i += 1; k += 1
            while j < len(right):
                nums[k] = right[j]; j += 1; k += 1

        merge_sort(0, len(nums))
        return nums