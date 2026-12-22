class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #checks if the same length if not then it is false
        if len(s)!=len(t):
            return False

        char1 = list(s)
        char2 = list(t)
        #sort strings in alphabetical order
        char1.sort()
        char2.sort()
        return char1 == char2
        #compare all character is strings
        #if equal return true
        #else return false