import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9i.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
k=s.index('static inline int parse'); e=s.index('\n',k); L0=s[k:e]
a0=s.index('template <class T>'); a1=s.index('\n',a0)
HB=['struct hkB { char m; hkB() { } hkB(bool b) { m = b; } operator bool() const { return m != 0; } };','struct hkB { char m; hkB() { } hkB(bool b) : m(b) { } operator int() const { return m; } };','struct hkB { char m; hkB() { } hkB(bool b) : m((char)b) { } operator bool() const { return m; } void operator=(bool b) { m = b; } };','struct hkB { char m; hkB() : m(0) { } hkB(bool b) { m = b; } operator bool() const { return m != 0; } };']
SI=["int i = 0; hkB g = false; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = true; } ","int i = 0; hkB g(false); if (b[0] == '+') { i++; } else if (b[0] == '-') { i++; g = true; } ","int i = 0; neg = false; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; neg = true; } "]
i0=L0.index('int i = 0;'); i1=L0.index('u32 base')
RI=['eat(s); char buf[256]; long long v = 0; NI s->setMark(255); int n = s->read(buf, 255); if (n) { long long w; int k = parse(buf, n, w, neg); v = w; s->rewindToMark(); s->skip(k); } EE out = (T)v;','eat(s); char buf[256]; long long v = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { NI long long w; int k = parse(buf, n, w, neg); v = w; s->rewindToMark(); s->skip(k); EE } out = (T)v;','eat(s); char buf[256]; long long v = 0; NI s->setMark(255); int n = s->read(buf, 255); if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); } EE out = (T)v;','eat(s); char buf[256]; long long v = 0; NI int k; if (rd(s, buf, n)) { k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); } EE out = (T)v;']
EE=['if (neg) v = -v;','v = neg ? -v : v;','if (neg) { v = -v; }','if (neg == true) v = -v;','if (neg != false) v = -v;']
NI=['hkB neg = false;','hkB neg;','hkB neg(false);']
fs=[];nm=[]
for a,b,c,d,f in itertools.product(range(4),range(3),range(3),range(5),range(3)):
    l=L0[:i0]+SI[b]+('neg = g; ' if b<2 else '')+L0[i1:]
    l=l.replace('char& neg','hkB& neg')
    x=s[:k].replace('struct Is',HB[a]+'\nstruct Is',1)+l+s[e:a0]+'template <class T> static inline void ri(Rd* s, T& out) { '+RI[c].replace('NI',NI[f]).replace('EE',EE[d])+' }'+s[a1:]
    fs.append(x); nm.append((a,b,c,d,f))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I),[y for y in I if re.match(r'b(eq|ne)-',y)])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
for c in range(5): print(c,[(k_,[r[0] for r in R if nm[r[1]][c]==k_][0]) for k_ in sorted(set(n[c] for n in nm))])
print(swd.ERR[:1])
open(S+'/c9k.cpp','w').write(fs[R[0][1]])
