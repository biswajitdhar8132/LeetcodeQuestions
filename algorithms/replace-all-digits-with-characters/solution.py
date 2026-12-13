class Solution:
    def replaceDigits(self, s: str) -> str:
        evenWord = []
        oddWord = []

        for i, char in enumerate(s):
            if i % 2 == 0:
                evenWord.append(char)
            else:
                oddWord.append(int(char))

        ans = []
        for i in range(len(oddWord)):
            ans.append(evenWord[i])
            ans.append(chr(ord(evenWord[i]) + oddWord[i]))

        # Handle odd-length strings where a trailing letter has no digit after it
        if len(evenWord) > len(oddWord):
            ans.append(evenWord[-1])

        return "".join(ans) 
        