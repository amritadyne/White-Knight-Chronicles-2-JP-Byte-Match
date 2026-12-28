import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9h.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
FO="for (; i < n; i++) { char c = b[i];"
assert 'U8 v = 0;' in s and FO in s
fs=[];nm=[]
DV=['U8 v = 0;','long long v = 0;','U8 v; v = 0;']
FR=[FO,"for (; i < n; ++i) { char c = b[i];","while (i < n) { char c = b[i];","const char* p = b + i; for (; i < n; i++, p++) { char c = *p;","const char* p = b + i; for (; i < n; i++) { char c = *p++;","const char* p = &b[i]; for (; i < n; ++p, ++i) { char c = *p;","int j = i; for (; j < n; j++) { char c = b[j];"]
for a,b,c,d in itertools.product(('int','long','u32','__SIZE_TYPE__','short','u8','long long'),('int','bool','void'),range(3),range(7)):
    x=s.replace('setMark(int limit)','setMark(%s limit)'%a)
    if b=='void': x=x.replace('virtual void setMark','virtual int setMark')
    if b=='bool': x=x.replace('virtual void setMark','virtual Rd* setMark')
    x=x.replace('U8 v = 0;',DV[c])
    y=FR[d]
    if d>=3 and d<6:
        k=x.index(DV[c]); x=x.replace(DV[c]+' '+' '*0,DV[c]+' ',1)
    x=x.replace(FO,y)
    if d==6: 
        k=x.index('static inline int digits'); e=x.index('\n',k); x=x[:k]+x[k:e].replace('return i;','return j;')+x[e:]
    if d==2: x=x.replace('v = v * base + d; }','v = v * base + d; i++; }')
    fs.append(x); nm.append((a,b,c,d))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I))
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
for c in range(4): print(c,[(k,[r[0] for r in R if nm[r[1]][c]==k][0]) for k in sorted(set(n[c] for n in nm))])
open(S+'/c9i.cpp','w').write(fs[R[0][1]])
