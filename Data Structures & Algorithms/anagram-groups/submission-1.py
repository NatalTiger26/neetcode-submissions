class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        list_freq = []

        for s in strs:
            freq = {}
            for char in s:
                freq[char] = freq.get(char, 0) + 1
            list_freq.append(freq)

        groups = []
        seen = []
        group_num = 0
        for i, freqs in enumerate(list_freq):
            if freqs not in seen:
                seen.append(freqs)
                groups.append([strs[i]])
            else:
                groups[seen.index(freqs)].append(strs[i])        
        return groups
        

        
        