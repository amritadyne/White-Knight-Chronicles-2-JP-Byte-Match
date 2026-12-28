import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9d.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
i=s.index('template <class T>'); j=s.index('extern "C" Is*')
D=['struct Nm { long long v; char neg; };|Nm q; q.v = 0;','struct Nm { long long v; char neg; Nm() : v(0) { } };|Nm q;','struct Nm { long long v; int neg; Nm() : v(0), neg(0) { } };|Nm q;','struct Nm { long long v; char neg; int k; int n; Nm() : v(0) { } };|Nm q;','struct Nm { char neg; long long v; Nm() : neg(0), v(0) { } };|Nm q;','struct Nm { long long v; };|Nm q; q.v = 0; char neg;','struct Nm { long long v; };|Nm q = { 0 }; char neg;','|long long v[1]; v[0] = 0; char neg;','|long long v[1] = { 0 }; char neg;','struct Nm { int hi; unsigned lo; };|union { long long v; Nm w; } q; q.v = 0; char neg;']
E=['if (NEG) V = -V; } out = (T)V;','if (__builtin_expect(NEG, 1)) V = -V; } out = (T)V;']
fs=[];nm=[]
for d,e,o,k in itertools.product(D,E,('if (n) {','if (n > 0) {'),(0,1)):
    df,de=d.split('|')
    V='q.v' if 'q' in de else 'v[0]'; N='neg' if 'char neg;' in de else 'q.neg'
    r=df+'\ntemplate <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[255]; '+de+' s->setMark(255); int n = s->read(buf, 255); '+o+' '+('int k = parse(buf, n, V, NEG);' if not k or 'int k;' not in df else 'q.k = parse(buf, n, V, NEG);')+' s->rewindToMark(); s->skip('+('k' if not k or 'int k;' not in df else 'q.k')+'); '+e+' }\n'
    r=r.replace('NEG',N).replace('V',V)
    x=s[:i]+r+s[j:]
    if 'int neg' in df: x=x.replace('char& neg','int& neg')
    fs.append(x); nm.append((D.index(d),E.index(e),o,k))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I),[y for y in I if re.match(r'b(eq|ne)-',y)],[y for y in I[60:86] if y.startswith('li ')])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:30]: print(r,nm[r[1]])
open(S+'/c9e.cpp','w').write(fs[R[0][1]])
