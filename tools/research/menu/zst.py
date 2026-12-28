# zst.py: runs of constant stores in every order, with u8 members that only get 0/1 as bool (a bool 0 is another register than a u8 0)
import re,itertools
from tailm import split
def forms(s,d=None):
    if d is not None:
        L=[l for l in d.split('\n') if l[:1]=='*']
        if not L or len(L)>24: return []
        if not any(re.search(r'\bst[bhwd]\b|\bstfs\b',l) for l in L): return []
    R=[]; pre,b,post,decl=split(s)
    ST=r'(?:[^;{}()]*?(?:->|\.)\w+|\(\((?:u8|u16|u32|int|float)\*\)(?:\w+|\(&[\w>.-]+\))\)\[\d+\]|[^;{}()]*?(?:->|\.)\w+|F(?:IELD|LD)\([^;{}]*?\)) = (?:\((?:u8|u16|u32|int|bool|void\*|char\*|float|\w+\*)\))?\(?-?(?:0x)?[\da-f.]+f?\)?;'
    c=0
    for m in re.finditer(r'(?:(?<=[;{}]) )(%s(?: %s)+)'%(ST,ST),b):
        c+=1
        if c>4: break
        P=re.findall(ST,m[1]); P=[p.strip() for p in P]; n=len(P)
        if n<2: continue
        if n<=4: O=[list(p) for p in itertools.permutations(P)]
        elif n<=9:
            O=[P]
            for i in range(n):
                for j in range(n):
                    if i!=j: Q=P[:]; Q.insert(j,Q.pop(i)); O.append(Q)
        else:
            O=[P]
            for i in range(n-1): Q=P[:]; Q[i],Q[i+1]=Q[i+1],Q[i]; O.append(Q)
        uniq=[]; [uniq.append(o) for o in O if o not in uniq]
        F=[]
        for p in P:
            q=re.search(r'(?:->|\.)(\w+) = (?:\(u8\))?\(?([01])\)?;',p)
            if q and re.search(r'\bu8 %s;'%q[1],pre) and q[1] not in F: F.append(q[1])
        T=[()]+[(f,) for f in F[:6]]
        if len(F)>1: T.append(tuple(F))
        for t in T:
            p2=pre; u2=lambda x:x
            for f in t: p2=re.sub(r'\bu8 %s;'%f,'bool %s;'%f,p2)
            for k,o in enumerate(uniq):
                y=' '.join(o)
                for f in t: y=re.sub(r'((?:->|\.)%s = )(?:\(u8\))?\(?([01])\)?;'%f,lambda q:q[1]+('false','true')[int(q[2])]+';',y)
                if not t and o==P: continue
                R.append(('zs%d_%s_%d'%(c,'.'.join(t),k),p2+b[:m.start()+1]+y+b[m.end():]+post))
    return R[:260]
