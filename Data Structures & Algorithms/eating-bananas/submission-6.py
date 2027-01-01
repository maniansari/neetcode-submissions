class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left=1
        right=max(piles)
        best=right
        ho=0
        while left <= right:
            mid=(left+right)//2
            for i in range(len(piles)):
                if piles[i]%mid != 0:
                    ho+=(piles[i]//mid)+1
                else:
                    ho+=(piles[i]//mid)
            if ho>h:
                left=mid+1
            
            elif ho<=h:
                right=mid-1
                if mid<best:
                    best=mid
            ho=0
        return best
            