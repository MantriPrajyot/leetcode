class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s=[]
        for i in bulbs:
            if i in s:
                s.remove(i)
            else:
                s.append(i)
        return sorted(s)
        