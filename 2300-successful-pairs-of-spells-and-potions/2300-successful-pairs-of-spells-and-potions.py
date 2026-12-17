import numpy as np

class Solution:
    def successfulPairs(self, spells, potions, success):
        p = np.sort(potions)
        need = -(-success // np.array(spells))
        return (len(p) - np.searchsorted(p, need)).tolist()