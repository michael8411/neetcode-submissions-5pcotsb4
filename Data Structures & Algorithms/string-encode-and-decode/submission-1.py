class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            strLen = len(string)
            result += str(strLen) + "#" + string
        return result

    def decode(self, s: str) -> List[str]:
        words = []
        i = 0

        while i < len(s):
            hash_pos = s.index("#", i)
            length = int(s[i:hash_pos])
            
            start = hash_pos + 1
            end = start + length
            words.append(s[start:end])

            i = end
        return words
    # 5#Hello5#World        