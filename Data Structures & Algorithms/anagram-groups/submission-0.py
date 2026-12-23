class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups={}
        for word in strs:
            #sort the word
            sort = "".join(sorted(word))
            key = sort
            #make the key

            #check if the sorted word exists in dict
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
            #if it does not exist create an empty list for it and add the original word

            #append the original word to the list
        return list(groups.values())