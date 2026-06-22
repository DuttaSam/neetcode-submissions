class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_dup={}
        for i in nums:
            if i in dict_dup:
                return True
            dict_dup[i]=1
        return False

