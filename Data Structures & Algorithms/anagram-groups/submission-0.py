import string
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        #store frequencies in an array of 0s size 26. use the alphabet array as a reference
        #if letter in the current word is at a certain psoition in the alphabet, we add 1
        #to that same index in the frequencies list.
        #then we convert it to a tuple so it is immutable, and use them as keys in a hashmap.
        allFrequencies=dict()
        frequencies=[0]*26
        alphabet=list(string.ascii_lowercase)
        for i in range (len(strs)):
            currentWord=strs[i]
            for j in range(len(currentWord)):
                letter=currentWord[j]
                for k in range(len(alphabet)):
                    if(letter==alphabet[k]):
                        frequencies[k]+=1
            if(tuple(frequencies) not in allFrequencies):
                allFrequencies[tuple(frequencies)]=[currentWord]
            else:
                allFrequencies[tuple(frequencies)].append(currentWord)
            frequencies=[0]*26
        result=list(allFrequencies.values())
        
        return result
                