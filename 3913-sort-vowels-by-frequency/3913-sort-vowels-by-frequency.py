class Solution:
    def sortVowels(self, s: str) -> str:
        a = re.split('([aeiou])', s)
        a[1::2] = chain(*starmap(repeat, Counter(a[1::2]).most_common()))
        return ''.join(a)