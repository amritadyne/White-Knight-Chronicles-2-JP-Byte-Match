import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9i.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
k=s.index('static inline int digits'); e=s.index('\n',k)
CH="u32 d; if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'B' && c <= 'F') d = c - 'A' + 10; else if (c >= 'b' && c <= 'f') d = c - 'a' + 10; else break; if (d >= base) break; "
fs=[];nm=[]
OT=re.search(r'digits\(const char\* b, int i, int n, u32 base, ([^)]*)& out\)',s).group(1)
SG=['const char* b, int i, int n, u32 base, OT& out','const char (&b)[256], int i, int n, u32 base, OT& out','const char* const b, int i, const int n, const u32 base, OT& out','const char* b, int n, int i, u32 base, OT& out','int i, const char* b, int n, u32 base, OT& out','const char* b, int& i, int n, u32 base, OT& out','const char* b, int i, int n, int base, OT& out','const char* b, int i0, int n, u32 base, OT& out','const char* b, int n, u32 base, OT& out, int i']
CA=['b, i, n, base, out','b, i, n, base, out','b, i, n, base, out','b, n, i, base, out','i, b, n, base, out','b, i, n, base, out','b, i, n, base, out','b, i, n, base, out','b, n, base, out, i']
BD=['U8 v = 0; for (; i < n; i++) { char c = b[i]; CH v = v * base + d; } out = v; return i;','out = 0; U8 v = 0; for (; i < n; i++) { char c = b[i]; CH v = v * base + d; } out = v; return i;','U8 v = 0; for (; i < n; i++) { char c = b[i]; CH v *= base; v += d; } out = v; return i;','U8 v = 0; for (; i < n; i++) { char c = b[i]; CH v = v * (U8)base + (U8)d; } out = v; return i;','U8 v = 0; const U8 w = base; for (; i < n; i++) { char c = b[i]; CH v = v * w + d; } out = v; return i;','U8 v(0); for (; i < n; i++) { const char& c = b[i]; CH v = v * base + d; } out = v; return i;','int j = i; U8 v = 0; for (; j < n; j++) { char c = b[j]; CH v = v * base + d; } out = v; return j;','U8 v = 0; if (i < n) do { char c = b[i]; CH v = v * base + d; i++; } while (i < n); out = v; return i;','U8 v = 0; for (; i != n; i++) { char c = b[i]; CH v = v * base + d; } out = v; return i;','out = 0; for (; i < n; i++) { char c = b[i]; CH out = out * base + d; } return i;','U8 v = 0; int j; for (j = i; j < n; j++) { char c = b[j]; CH v = v * base + d; } out = v; return j;','U8 v = 0; for (; ; i++) { if (i >= n) break; char c = b[i]; CH v = v * base + d; } out = v; return i;']
for a,b,cc in itertools.product(range(9),range(12),(0,1,2)):
    bd=BD[b].replace('CH ',CH)
    if a==7: bd='int i = i0; '+bd
    if cc==1: bd=bd.replace('u32 d; if (c >=','u32 d; int e_ = c; if (c >=')if 0 else bd.replace('char c','int c').replace('const int& c','const char& c')
    if cc==2: bd=bd.replace('if (d >= base) break;','if (!(d < base)) break;')
    l='static inline int digits('+SG[a].replace('OT',OT)+') { '+bd+' }'
    x=s[:k]+l+s[e:]
    x=x.replace('return digits(b, i, n, base, out);',('return digits('+CA[a]+');') if a!=5 else 'digits(b, i, n, base, out); return i;')
    fs.append(x); nm.append((a,b,cc))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I))
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
for c in range(3): print(c,[(k,[r[0] for r in R if nm[r[1]][c]==k][0]) for k in sorted(set(n[c] for n in nm))])
if R[0][0]<2: open(S+'/c9j.cpp','w').write(fs[R[0][1]])
