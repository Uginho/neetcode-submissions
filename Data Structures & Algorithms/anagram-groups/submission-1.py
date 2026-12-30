class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        # Parse through strs w word
        for word in strs:
            # takes the str chars and joins them together w no spaces inbetween ("") then sorts it, assigns it as key
            key = "".join(sorted(word))
            # Checks if key (word) is in the hash, first handles the case if not. if not, create an empty list and add that word into it
            if key not in groups:
                groups[key] = []
            # if it is in the groups hash, add the word to that list  
            groups[key].append(word)
        # return the value of the hash(or dictionary) using the .values function
        return list(groups.values())