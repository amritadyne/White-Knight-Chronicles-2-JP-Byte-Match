import ins23; from ins23 import *
X.clear()
MV='fn_00bc2ef0(%s + 1, %s, (m - pos) * sizeof(u16)); *%s = index(e);'
def mv(p): return MV%(p,p,p)
IN2={'l':INS['l'],
'q':'u16* p = t + pos; '+mv('p')+' t = p;',
'q2':'u16* p = &t[pos]; '+mv('p')+' t = p;',
'q3':'u32 at = (u32)t + pos * 2; t = (u16*)at; '+mv('t'),
'q4':'u32 at = pos * 2; t = (u16*)((u32)t + at); '+mv('t'),
'q5':'u32 at = pos * 2; t = (u16*)((char*)t + at); '+mv('t'),
'q6':'t = (u16*)((char*)t + pos * 2); '+mv('t'),
'q7':'t = indices() + pos; '+mv('t'),
'q8':'t = (u16*)((u32)block->base + table + pos * 2); '+mv('t'),
'q9':'t = (u16*)((u32)t + (pos << 1)); '+mv('t'),
'qa':'t = &indices()[pos]; '+mv('t'),
'qb':'t = (u16*)((int)t + (int)pos * 2); '+mv('t'),
'qc':'t = (u16*)((int)pos * 2 + (int)t); '+mv('t'),
'qd':'t = (u16*)((u32)t + (u32)(pos * sizeof(u16))); '+mv('t')}
if __name__=='__main__':
    for i in IN2:
        for u in ('r','-','i3'):
            for m in ('nn','c3','cl2','-','c2'):
                for f in (('y','yy','-'),('y','y','k')): X[i,u,m,f]=rp(base(*f),(T1,IN2[i]),(L,FM['a']),*UPF[u],*MM[m])
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(st,X),key=lambda z:(z[0]))
    for z in Z[:12]: print(*z)
    if Z[0][0]==0: open(S+'/bd4e.cpp','w').write(X[Z[0][1]])
