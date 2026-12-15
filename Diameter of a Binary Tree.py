# Leetcode 543. Diameter of Binary Tree
# Problem Link: https://leetcode.com/problems/diameter-of-binary-tree/


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# time complexity: O(N) where N is the number of nodes in the tree. We visit each node once.
# space complexity: O(H) where H is the height of the tree. This space is
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        answer = 0
        def getLength(node):
            nonlocal answer 
            if not node:
                return 0 
            
            left = getLength(node.left)
            right = getLength(node.right)
            answer = max(answer, left + right)

            return 1 + max(left, right)
        
        getLength(root)
        return answer 