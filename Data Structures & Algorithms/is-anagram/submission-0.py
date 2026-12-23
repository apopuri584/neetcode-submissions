class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        

        if len(s) != len(t):
            return False
        
        s_char_count = dict.fromkeys(s, 0)

        for ch in s:
            s_char_count[ch] += 1

        t_char_count = dict.fromkeys(t, 0)

        for ch in t:
            t_char_count[ch] += 1
        
        for ch in s_char_count:
            if ch not in t_char_count:
                return False
            else:
                if s_char_count[ch] != t_char_count[ch]:
                    return False
        
        return True

            


        