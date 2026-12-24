class Solution:
    def transformStr(self, s: str, a: List[str]) -> List[bool]:
        z=s.count('0')
        p=[i for i,x in enumerate(s) if x=='0']
        ans=[]
        for t in a:
            t=list(t)
            q=t.count('?')
            c=t.count('0')
            if c>z or c+q<z:
                ans.append(False)
                continue
            need=z-c
            for i,x in enumerate(t):
                if x=='?':
                    if need:
                        t[i]='0'
                        need-=1
                    else:
                        t[i]='1'
            v=[i for i,x in enumerate(t) if x=='0']
            ans.append(all(p[i]>=v[i] for i in range(z)))
        return ans