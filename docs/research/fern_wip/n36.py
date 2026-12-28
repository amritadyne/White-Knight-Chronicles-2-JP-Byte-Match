import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9i.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
k=s.index('static inline int digits'); e=s.index('\n',k)
CH="u32 d; if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'B' && c <= 'F') d = c - 'A' + 10; else if (c >= 'b' && c <= 'f') d = c - 'a' + 10; else break; if (d >= base) break; v = v * base + d; "
fs=[];nm=[]
PI=['const char* p = b + i; ','const char* p = &b[i]; ','const char* p = b; p += i; ','const char* p = b + (u32)i; ','const char* p = (const char*)((u32)b + i); ']
LP=['for (; i < n; i++, p++) { char c = *p; CH}','for (; i < n; ++i) { char c = *p++; CH}','for (; i < n; p++, i++) { char c = *p; CH}','for (; i < n; i++) { char c = *p; ++p; CH}','for (int j = i; j < n; j++) { char c = *p; ++p; CH i++; }','int m = n - i; while (m-- > 0) { char c = *p; ++p; CH i++; }','while (i < n) { char c = *p; CH ++p; ++i; }','for (; i < n; ++i) { char c = p[0]; p = p + 1; CH}','for (; i < n; i++) { char c = *p; p += 1; CH}','for (; i < n; i++) { char c = b[i]; CH}']
VP=['V P','P V','V;P']
SG=['const char* b, int i, int n, u32 base, long long& out','const char (&b)[256], int i, int n, u32 base, long long& out']
OUT=['out = v; return i;','out = v; return (int)(p - b);']
for a,b,c,d,o in itertools.product(range(5),range(10),range(2),range(2),range(2)):
    pre=('U8 v = 0; '+PI[a]) if c==0 else (PI[a]+'U8 v = 0; ')
    bd=pre+LP[b].replace('CH',CH)+' '+OUT[o]
    fs.append(s[:k]+'static inline int digits('+SG[d]+') { '+bd+' }'+s[e:]); nm.append((a,b,c,d,o))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I))
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
for c in range(5): print(c,[(k_,[r[0] for r in R if nm[r[1]][c]==k_][0]) for k_ in sorted(set(n[c] for n in nm))])
print(swd.ERR[:1])
R=[r for r in R if nm[r[1]][1]!=9]
open(S+'/c9o.cpp','w').write(fs[R[0][1]])
