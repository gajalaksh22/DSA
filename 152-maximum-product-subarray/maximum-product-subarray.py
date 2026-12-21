class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
 
        # No non-empty subarray exists.
        if n == 0:
            return 0
 
        current_max = nums[0]
        current_min = nums[0]
        max_product = nums[0]
 
        for index in range(1, n):
            current_value = nums[index]
 
            # Preserve both previous states because
            # a negative value can swap their roles.
            previous_max = current_max
            previous_min = current_min
 
            # Either start fresh or extend one of
            # the previous product subarrays.
            current_max = max(
                current_value,
                previous_max * current_value,
                previous_min * current_value
            )
 
            current_min = min(
                current_value,
                previous_max * current_value,
                previous_min * current_value
            )
 
            # Record the best product found anywhere so far.
            if current_max > max_product:
                max_product = current_max
 
        return max_product