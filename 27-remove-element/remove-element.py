class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        
        read = 0
        write = 0
        for read in range(len(nums)):
            if nums[read] != val:
                nums[write] = nums[read]
                write += 1

        return len(nums[:write])