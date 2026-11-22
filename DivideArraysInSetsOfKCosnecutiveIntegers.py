# Leetcode Link: https://leetcode.com/problems/divide-array-in-sets-of-k-consecutive-numbers/
# Category: Hashing, Greedy, Sorting
# Difficulty: Medium

class Solution:
    def isPossibleDivide(self, nums: list[int], k: int) -> bool:
        '''
        This is evry similar to another problem on leetcode called hand of straight.
        The core idea here is to store the input and frequency in a map. 

        Once, u have that then just update frequency as u group them together and then u are done. 

        One preliminary basic check would  be to see if the input size is divisible by k or not. 

        Time and space complexity of this would be O(n logn) -  this is because of sorting the input to dins the consecutive sequence 

        Now let's code! 
        '''

        inp = defaultdict(int)
        n = len(nums)
        smallest = float('inf')

        if n % k != 0:
            return False 

        for num in nums: 
            inp[num] += 1
            smallest = min(smallest, num)
        
        numbers = sorted(inp.keys())
        for i in numbers:
            while inp[i]:
                for add in range(k):
                    num = i + add 
                    if inp[num] == 0:
                        return False 
                    inp[num] -= 1
        
        return True 


        