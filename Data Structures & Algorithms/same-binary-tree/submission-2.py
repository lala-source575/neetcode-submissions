# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.equivalent = True

        def dfs(currP, currQ):
            if not currP and not currQ: 
                return True
            if not currP or not currQ:
                #to update self.equivalent
                self.equivalent = False
                #return here so the rest of the code doesn't run
                return self.equivalent

            left = dfs(currP.left, currQ.left)
            right = dfs(currP.right, currQ.right)

            if (currP.val != currQ.val):
                self.equivalent = False
            
        dfs(p, q)
        return self.equivalent