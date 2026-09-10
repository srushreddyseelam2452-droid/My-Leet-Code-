class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
       
        nums.sort()
        closest_sum = float('inf')
        
        # Step 2: Iterate through the array
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            
            # Step 3: Two-pointer approach
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]
                
                # If we find the exact target, return it immediately
                if current_sum == target:
                    return current_sum
                
                # Update the closest sum found so far
                if abs(current_sum - target) < abs(closest_sum - target):
                    closest_sum = current_sum
                
                # Move pointers based on the comparison with target
                if current_sum < target:
                    left += 1
                else:
                    right -= 1
                    
        return closest_sum
