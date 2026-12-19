class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()
        for idx, num in enumerate(nums):
            if idx == len(nums) - k:
                return num