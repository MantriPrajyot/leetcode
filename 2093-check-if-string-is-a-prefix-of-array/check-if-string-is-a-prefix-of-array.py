class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        x=False
        ans=''
        for i in range(len(words)):
            ans=ans+words[i]
            if ans==s:
                x=True
                break
        if x==True:
            return True
        return False

        