class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result=[0]*len(temperatures)
        indices=[]
        for i, temp in enumerate(temperatures):
            while indices and temperatures[indices[-1]]< temp:
                index=indices.pop()
                result[index]=i-index
            indices.append(i)
        
        return result
                