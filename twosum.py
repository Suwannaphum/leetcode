class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            left_hand = nums[i]

            for j in range(i+1, len(nums)):
                right_hand = nums[j]

                if left_hand + right_hand == target:
                    return [i, j]