import sys,re,itertools,random; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/00118cc4.cpp').read(); b=ns(s); print(b)
def best(L):
    global s,b
    R=[(ns(t),n,t) for n,t in L]
    v,n,t=min(R,key=lambda x:x[0]); print(sorted((r[0],r[1]) for r in R)[:3],flush=True)
    if v<b: b=v; s=t
a='if (!stub_000fbc24(s, &r)) { stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 1); p->f12 = 0; p->h6 = 5; return 0; } p->h6 = 6; return 0; }'
c='if (stub_000fbc24(s, &r)) { p->h6 = 6; return 0; } stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 1); p->f12 = 0; p->h6 = 5; return 0; }'
c2='if (stub_000fbc24(s, &r)) { p->h6 = 6; return 0; } else { stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 1); p->f12 = 0; p->h6 = 5; return 0; } }'
a2='if (fn_0054bb50()) { stub_00114ae0(s, hs("e00_join_quest_wait"), 0, 1); fn_00258d18(g_014dcb38); fn_0054bda8(); dt(); p->h6 = 3; return 0; } stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 0); p->h6 = 4; return 0; }'
d2='if (!fn_0054bb50()) { stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 0); p->h6 = 4; return 0; } stub_00114ae0(s, hs("e00_join_quest_wait"), 0, 1); fn_00258d18(g_014dcb38); fn_0054bda8(); dt(); p->h6 = 3; return 0; }'
assert a in s and a2 in s
sf='static inline int ff(Pp* p, int h) { p->f12 = 0; p->h6 = h; return 0; }\nextern "C" int fn_00118cc4'
best([(str((i,j,k)),(s.replace(a,x).replace(a2,y)) if not k else re.sub(r'p->f12 = 0; p->h6 = (\d); return 0;',r'return ff(p, \1);',s.replace(a,x).replace(a2,y)).replace('extern "C" int fn_00118cc4',sf)) for i,x in enumerate((a,c,c2)) for j,y in enumerate((a2,d2)) for k in (0,1)])
best([('f110 int',s.replace('void fn_0040f110','int fn_0040f110')),('u32',s.replace('void fn_0040f110(void*','void fn_0040f110(u32').replace('fn_0040f110(o','fn_0040f110((u32)o')),('g',s.replace('void* fn_0040b90c','u32 fn_0040b90c').replace('void* o = fn_0040b90c','u32 o = fn_0040b90c').replace('fn_0040f110(o','fn_0040f110((void*)o').replace('fn_0040de98(o','fn_0040de98((void*)o'))])
m=re.search(r'(r\.\w+ = [^;]*; ?){8}',s); A=re.findall(r'r\.\w+ = [^;]*;',m[0]); print(A)
import time; t0=time.time()
random.seed(3)
while time.time()-t0<70 and b>99:
    B=A[:]; i,j=random.sample(range(8),2); x=B.pop(i); B.insert(j,x)
    t=s.replace(m[0],' '.join(B)+' '); v=ns(t)
    if v<=b:
        if v<b: print(v,B,flush=True)
        s=t; b=v; m=re.search(r'(r\.\w+ = [^;]*; ?){8}',s); A=B
open('build/heron/uk/00118cc4.cpp','w').write(s)
