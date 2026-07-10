class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        #this will hold the list of dicts
        lod = []
        #this will hold the return result
        res = []

        for str in strs:
            match = False
            # create the dict for THIS string
            nd = {}
            for s in str:
                nd[s] = nd.get(s, 0) + 1
            for i, l in enumerate(lod):
            # does this str match any existing subgroups?
                if nd == l:
                    #append to the result
                    res[i].append(str)
                    match = True
                    break
            if not match:
                res.append([str])
                lod.append(nd)
                # if not, create a new subgroup and a new dict
        return res
            

        