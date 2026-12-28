class Solution:
    def judgeCircle(self, moves: str) -> bool:
        x=0
        y=0
        for i in range(len(moves)):
            if moves[i]=="U":
                x=x+1
            elif moves[i]=="D":
                x=x-1
            elif moves[i]=="R":
                y=y+1
            else:
                y=y-1
        if y==0 and x==0:
            return True
        else:
            return False
        