import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9f.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
i=s.index('template <class T>'); j=s.index('extern "C" Is*'); p=s.index('static inline int parse')
s0=s[:p]; PA=s[p:i]
E=['out = (T)(neg ? -v : v);','if (neg) v = -v; out = (T)v;','if (neg) { v = -v; } out = (T)v;','if (__builtin_expect(neg, 1)) v = -v; out = (T)v;','return neg ? -v : v;','if (neg) v = -v; return v;','if (neg) return -v; return v;']
PI=['int i = 0; neg = 0; if (b[0] == \'+\') { i = 1; } else if (b[0] == \'-\') { i = 1; neg = 1; }',"int i = 0; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; neg = 1; }","int i = 0; if (b[i] == '+') { i++; } else if (b[i] == '-') { neg = 1; i++; }","int i = 0; neg = b[0] == '-'; if (b[0] == '+' || neg) i = 1;"]
assert PI[0] in PA
B=['if (n) { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); }','if (n) { int k; k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); }','if (n) { long long w; int k = parse(buf, n, w, neg); v = w; s->rewindToMark(); s->skip(k); }','if (n) { U8 w; int k = parse(buf, n, w, neg); v = w; s->rewindToMark(); s->skip(k); }','int k = 0; if (n) { k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); }']
fs=[];nm=[]
for e,pi,b,vt,nt,ini,dg in itertools.product(range(7),range(4),range(5),('long long','U8'),('char',),(0,1),(0,1)):
    vv,nn=vt+' v = 0;',nt+' neg = 0;'
    bd='eat(s); char buf[256]; '+(nn+' '+vv if ini else vv+' '+nn)+' s->setMark(255); int n = s->read(buf, 255); '+B[b]+' '+E[e]
    if 'return' in E[e]: r='static inline '+vt+' rv(Rd* s) { '+bd+' }\ntemplate <class T> static inline void ri(Rd* s, T& out) { out = (T)rv(s); }\n'
    else: r='template <class T> static inline void ri(Rd* s, T& out) { '+bd+' }\n'
    ot='U8' if (b==3 or (b!=2 and vt=='U8')) else 'long long'
    x0=s0.replace('long long& out',ot+'& out')
    if dg: x0=x0.replace('U8 v = 0;','long long v = 0;')
    x=x0+PA.replace(PI[0],PI[pi]).replace('long long& out',ot+'& out').replace('[255]','[256]')+r+s[j:]
    fs.append(x); nm.append((e,pi,b,vt,ini,dg))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I),[y for y in I if re.match(r'b(eq|ne)-',y)],[y for y in I[60:86] if y.startswith('li ')])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:12]: print(r,nm[r[1]])
print([(r,nm[r[1]]) for r in R if len(r)>3 and (r[3] or len(r[4])>1)][:5])
open(S+'/c9g.cpp','w').write(fs[R[0][1]])
