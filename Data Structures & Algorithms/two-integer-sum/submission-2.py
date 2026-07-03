class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        check_dict={}

        for i in range(len(nums)):

            j=target-nums[i]
            if j in check_dict:
                return[check_dict[j],i]

            if nums[i] not in check_dict:
                check_dict[nums[i]]=i