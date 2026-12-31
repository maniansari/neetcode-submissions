class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
       rows=len(matrix)
       cols=len(matrix[0])
       left=0
       right=rows*cols-1

       while left<=right:
            mid=(left+right)//2
            val=matrix[mid//cols][mid%cols]
            if target==val:
                return True
            elif target < val:
                right=mid-1
            elif target > val:
                left=mid+1
       return False
        
        
          


