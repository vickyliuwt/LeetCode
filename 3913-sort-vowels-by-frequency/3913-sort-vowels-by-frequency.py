class Solution:
    def sortVowels(self, s: str) -> str:
        a = re.split('([aeiou])', s)
        a[1::2] = Counter(dict(Counter(a[1::2]).most_common())).elements()
        return ''.join(a)