import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9i.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
k=s.index('static inline int digits')
HD=s[:k]
CH="u32 d; if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'B' && c <= 'F') d = c - 'A' + 10; else if (c >= 'b' && c <= 'f') d = c - 'a' + 10; else break; if (d >= base) break; "
LP=['for (; i < n; i++) { char c = b[i]; CHv = v * base + d; }','for (; i < n; ++i) { char c = b[i]; CHv *= base; v += d; }']
# digits: (decl, call-expression given b,i,n,base giving value in $W, pos in $I)
DG=['static inline U8 digits(const char* b, int& i_, int n, u32 base) { int i = i_; U8 v = 0; LP i_ = i; return v; }','static inline U8 digits(const char* b, int& i, int n, u32 base) { U8 v = 0; LP return v; }','static inline U8 digits(const char* b, int i, int n, u32 base, int& e) { U8 v = 0; LP e = i; return v; }','static inline U8 digits(const char* b, int i, int n, u32 base, int* e) { U8 v = 0; LP *e = i; return v; }']
PF="GI if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = 1; } neg = g; u32 base BI; if (n > i + 3 && b[i] == '0' && (b[i + 1] == 'x' || b[i + 1] == 'X') && isX(b[i + 2])) { base = 16; i += 2; } else if (n > i + 2 && b[i] == '0' && isD(b[i + 1])) { base = 8; i += 1; } BE"
GI=['int i = 0; char g = 0;','char g = 0; int i = 0;']
def parse(p,d,g,be):
    b=PF.replace('GI',GI[g]).replace('BI','' if be else '= 10').replace('BE','else base = 10;' if be else '')
    c={0:'digits(b, i, n, base)',1:'digits(b, i, n, base)',2:'digits(b, i, n, base, i)' ,3:'digits(b, i, n, base, &i)'}[d]
    if p==0: return 'static inline int parse(const char (&b)[256], int n, WT& out, char& neg) { '+b+' out = '+c+'; return i; }','WT w; int k = parse(buf, n, w, neg); v = w;'
    if p==1: return 'static inline WT parse(const char (&b)[256], int n, int& k, char& neg) { '+b+' WT r = '+c+'; k = i; return r; }','int k; v = parse(buf, n, k, neg);'
    if p==2: return 'static inline WT parse(const char (&b)[256], int n, int& i, char& neg) { '+b.replace('int i = 0;','i = 0;')+' return '+c+'; }','int k; v = parse(buf, n, k, neg);'
    if p==3: return 'static inline int parse(const char (&b)[256], int n, WT& out, char& neg) { '+b+' out = '+c+'; return i; }','int k = parse(buf, n, v, neg);'
RI='template <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[256]; WT v = 0; char neg = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { PC s->rewindToMark(); s->skip(k); } if (__builtin_expect(neg, 1)) v = -v; out = (T)v; }\nextern "C" Is* fn_00c9d710(Is* t, int& out) { ri(t->s, out); return t; }\n'
fs=[];nm=[]
for d,l,p,g,be,wt,xx in itertools.product(range(4),(0,1),range(4),(0,1),(0,1),('long long','U8'),(0,1,2)):
    P,c=parse(p,d,g,be)
    r=RI.replace('PC',c)
    if xx==1: r=r.replace('if (__builtin_expect(neg, 1))','if (neg)')
    if xx==2: r=r.replace('char neg = 0;','char neg;').replace('if (__builtin_expect(neg, 1))','if (neg)')
    fs.append(HD+DG[d].replace('LP',LP[l]).replace('CH',CH)+'\n'+(P+'\n'+r).replace('WT',wt)); nm.append((d,l,p,g,be,wt,xx))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I))
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
for c in range(7): print(c,[(k_,[r[0] for r in R if nm[r[1]][c]==k_][0]) for k_ in sorted(set(n[c] for n in nm))])
print(swd.ERR[:1])
open(S+'/c9n.cpp','w').write(fs[R[0][1]])
