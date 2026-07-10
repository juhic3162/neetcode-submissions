class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # could do a key value, putting the value we need as the key and the index as the value

        dict = {}
        for i, n in enumerate(nums):
            if not dict.get(n) == None:
                #exists! we have our sol
                # the dict should already hold the value with a smaller index
                return [dict.get(n), i]
            dict[target - n] = i
        