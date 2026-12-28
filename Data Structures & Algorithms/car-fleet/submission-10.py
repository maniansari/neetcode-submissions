class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet=0
        prev=[]
        for p, s in sorted(zip(position, speed), reverse=True):
            t = (target - p) / s
            
            if not prev or t > prev[-1] :
                fleet+=1
                prev.append(t)
            
        return fleet     

