class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        #hash table solution
        
        solution = []   
        num_needed = {}
        subtracted_list = []


        for index in range(len(nums)):
            sub_num = target - nums[index]
            num_needed[sub_num] = index
            
        
        for index in range(len(nums)):
            if nums[index] in num_needed and index != num_needed[nums[index]]:
                solution.append(index)
                solution.append(num_needed[nums[index]])
                break


        return solution



        