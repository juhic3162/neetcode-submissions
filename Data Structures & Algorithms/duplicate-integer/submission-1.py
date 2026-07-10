class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # here, we are dealing with duplicates
        # no repeats allowed -> set/dict
        numsSet = set(nums)
        if len(numsSet) < len(nums):
            return True
        return False
    