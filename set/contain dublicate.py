class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        s=set(nums)
        if len(nums)==len(s):
            return False
        else:
            return True
