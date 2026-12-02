# Leetcode problem: https://leetcode.com/problems/first-bad-version/
# Category: Binary Search, Interactive, Array

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        '''
        seems like binary search version. 
        time complexity: O(log n) where n is the number of versions. This is because we are using binary search to find the first bad version, which reduces the search space by half in each iteration.
        space complexity: O(1) as we are using a constant amount of space for variables
        '''

        l = 0 
        r = n 
        answer = n 

        while l <= r: 
            mid = l + (r - l) // 2

            if isBadVersion(mid):
                answer = mid 
                r = mid - 1 
            else:
                l = mid + 1 
        
        return answer 