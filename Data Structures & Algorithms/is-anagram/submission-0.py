class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # possile solution: create a dict
        # remove from the dict each time
        dict = {}
        for st in s:
            dict[st] = dict.get(st, 0) + 1
        for tst in t:
            dict[tst] = dict.get(tst, 0) - 1
        for i in dict.values():
            if not i == 0:
                return False

        return True
        