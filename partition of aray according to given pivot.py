class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        l_1=[]
        l_2=[]
        l_3=[]
        for i in range(len(nums)):
            if nums[i]<pivot:
                l_1.append(nums[i])
            elif nums[i]>pivot:
                l_2.append(nums[i])
            else:
                l_3.append(nums[i])
                
        return(l_1+l_3+l_2)
