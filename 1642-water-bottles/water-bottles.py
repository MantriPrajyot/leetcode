class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        add=numBottles
        while numBottles>=numExchange:
            x=numBottles//numExchange
            y=numBottles%numExchange
            add=add+x
            numBottles=x+y
        return add




        