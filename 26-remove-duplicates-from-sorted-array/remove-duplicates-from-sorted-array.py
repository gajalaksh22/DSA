class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        read = 0
        write = 0
        for read in range(len(nums)):
            if nums[read] != nums[write]:
                write += 1
                nums[write] = nums[read]
                
        return len(nums[:write+1])