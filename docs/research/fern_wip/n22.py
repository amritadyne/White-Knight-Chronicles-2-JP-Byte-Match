import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9b.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
i=s.index('template <class T>'); j=s.index('extern "C" Is*')
E=['if (neg) v = -v; } out = (T)v;','v = neg ? -v : v; } out = (T)v;','v *= neg ? -1 : 1; } out = (T)v;','v = (neg ? -1 : 1) * v; } out = (T)v;','if (__builtin_expect(neg, 0)) v = -v; } out = (T)v;','if (__builtin_expect(neg != 0, 0)) v = -v; } out = (T)v;','while (neg) { v = -v; break; } } out = (T)v;','for (; neg; neg = 0) v = -v; } out = (T)v;','out = neg ? (T)-v : (T)v; } else out = 0;','out = (T)(neg ? -v : v); } else out = (T)v;','if (!neg) { } else v = -v; } out = (T)v;','switch (neg) { case 0: break; default: v = -v; } } out = (T)v;','if (neg == 1) v = -v; } out = (T)v;','v = sg(v, neg); } out = (T)v;','if (neg) { v = 0 - v; } } out = (T)v;','do { if (!neg) break; v = -v; } while (0); } out = (T)v;','if (neg) { ng(v); } } out = (T)v;']
NG=['char neg;','bool neg;','signed char neg;','char neg = 0;']
VV=['long long v = 0;','U8 v = 0;','static const U8 z = 0; long long v = z;','volatile long long v0 = 0; long long v = v0;']
fs=[];nm=[]
pre='static inline long long sg(long long v, char n) { return n ? -v : v; }\nstatic inline void ng(long long& v) { v = -v; }\n'
for a,(e,n,v,o) in enumerate(itertools.product(E,NG,VV[:2],('if (n) {','if (n != 0) {','if (n > 0) {'))):
    r='template <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[255]; '+v+' s->setMark(255); int n = s->read(buf, 255); '+o+' '+n+' int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); '+e+' }\n'
    x=s[:i]+pre+r+s[j:]
    if v[0]=='U': x=x.replace('long long& out','U8& out').replace('long long& v','U8& v')
    if n.startswith('bool'): x=x.replace('char& neg','bool& neg')
    if n.startswith('signed'): x=x.replace('char& neg','signed char& neg')
    fs.append(x); nm.append((E.index(e),n,v[:4],o))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I),[y for y in I if re.match(r'b(eq|ne)-',y)],[y for y in I[60:80] if y.startswith('li ')])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
print([ (r,nm[r[1]]) for r in R if r[3:] and r[3]][:6])
for k in range(len(E)): 
    q=[r for r in R if nm[r[1]][0]==k][0]; print(k,q)
open(S+'/c9c.cpp','w').write(fs[R[0][1]])
