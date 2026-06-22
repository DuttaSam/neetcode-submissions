class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        check_dict={}

        if len(s) != len(t):
            return False

        for i in s:
            if i not in check_dict:
                check_dict[i]=1
            else:
                check_dict[i]+=1
        
        # print(check_dict)
        for j in t:
            if j not in check_dict:
                return False

            check_dict[j]-=1
        
            if check_dict[j]<0:
                return False
                
        return True