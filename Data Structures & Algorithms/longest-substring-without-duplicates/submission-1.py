class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}      # char -> último índice
        left = 0
        best = 0

        for right, char in enumerate(s):     # right lo da el loop, no tú
            if char in last and last[char] >= left:   # ¿lo vi DENTRO de mi ventana?
                left = last[char] + 1                 # salto directo, no +=1
            last[char] = right                        # siempre actualizo el dict
            best = max(best, right - left + 1)        # siempre actualizo el máximo
            
        return best

    