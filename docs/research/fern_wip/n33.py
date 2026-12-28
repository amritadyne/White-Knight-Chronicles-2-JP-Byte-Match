import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9i.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
k=s.index('static inline int parse'); e=s.index('\n',k); L0=s[k:e]
a0=s.index('template <class T>'); a1=s.index('\n',a0)
HB=['union hkB { char m; hkB() { } hkB(bool b) { m = b; } operator bool() const { return m != 0; } };','struct hkB { union { char m; char n; }; hkB() { } hkB(bool b) { m = b; } operator bool() const { return m != 0; } };','struct hkB { char m : 8; hkB() { } hkB(bool b) { m = b; } operator bool() const { return m != 0; } };','typedef int hkB;','struct hkB { char m[1]; hkB() { } hkB(bool b) { m[0] = b; } operator bool() const { return m[0] != 0; } };','union hkB { char m; bool q; hkB() { } hkB(bool b) { m = b; } operator bool() const { return m; } };']
SI=["int i = 0; hkB g = false; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = true; } ","int i = 0; neg = false; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; neg = true; } ","int i = 0; neg = false; if (b[0] == '+') { ++i; } else if (b[0] == '-') { neg = true; ++i; } "]
i0=L0.index('int i = 0;'); i1=L0.index('u32 base')
RI=['eat(s); char buf[256]; long long v = 0; NI s->setMark(255); int n = s->read(buf, 255); if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); EE } out = (T)v;','eat(s); char buf[256]; long long v = 0; NI s->setMark(255); int n = s->read(buf, 255); if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); } EE out = (T)v;','eat(s); char buf[256]; long long v = 0; NI s->setMark(255); if (int n = s->read(buf, 255)) { long long w; int k = parse(buf, n, w, neg); v = w; s->rewindToMark(); s->skip(k); } else neg = false; EE out = (T)v;','eat(s); long long v = 0; NI rp(s, v, neg); EE out = (T)v;','eat(s); long long v = 0; NI if (rq(s, v, neg)) { EE } out = (T)v;','eat(s); long long v; NI rr(s, v, neg); EE out = (T)v;','eat(s); long long v; NI if (rs(s, v, neg)) { EE } out = (T)v;']
RP='static inline void rp(Rd* s, long long& v, hkB& neg) { char buf[256]; s->setMark(255); int n = s->read(buf, 255); if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); } }\nstatic inline bool rq(Rd* s, long long& v, hkB& neg) { char buf[256]; s->setMark(255); int n = s->read(buf, 255); if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); return true; } return false; }\nstatic inline void rr(Rd* s, long long& v, hkB& neg) { char buf[256]; v = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); } }\nstatic inline bool rs(Rd* s, long long& v, hkB& neg) { char buf[256]; v = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); return true; } return false; }\n'
EE=['if (neg) v = -v;','v = neg ? -v : v;','if (neg) { v = -v; }','if (neg == true) v = -v;','if (neg != false) v = -v;']
NI=['hkB neg = false;','hkB neg;','hkB neg; neg = false;']
fs=[];nm=[]
for a,b,c,d,f in itertools.product(range(6),range(3),range(7),(0,1),range(3)):
    l=L0[:i0]+SI[b]+('neg = g; ' if b<1 else '')+L0[i1:]
    l=l.replace('char& neg','hkB& neg')
    x=s[:k].replace('struct Is',HB[a]+'\nstruct Is',1)+l+s[e:a0]+RP+'template <class T> static inline void ri(Rd* s, T& out) { '+RI[c].replace('NI',NI[f]).replace('EE',EE[d])+' }'+s[a1:]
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
open(S+'/c9m.cpp','w').write(fs[R[0][1]])
