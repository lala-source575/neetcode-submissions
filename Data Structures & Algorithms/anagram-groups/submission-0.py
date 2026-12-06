class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #Creates a dictionary where any new key automatically starts with an empty list
        final = defaultdict(list)

        for i in strs: 
            count = [0] * 26
            for char in i: 
                count[ord(char) - ord("a")] += 1

            final[tuple(count)].append(i)

        return list(final.values())
            

        