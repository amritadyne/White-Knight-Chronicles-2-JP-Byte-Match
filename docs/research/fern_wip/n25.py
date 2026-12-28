import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9d.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
i=s.index('template <class T>'); j=s.index('extern "C" Is*')
E=['out = (T)(neg ? -v : v);','if (neg) v = -v; out = (T)v;','out = neg ? (T)-v : (T)v;','if (neg) v = -v; out = (T)v;']
fs=[];nm=[]
P0=s
for e,vt,nt,ini,bb,o in itertools.product(range(3),('long long','U8'),('char','bool','signed char'),('V neg0','neg0 V'),('255','256'),('n','n > 0','n != 0')):
    vv,nn=vt+' v = 0;',nt+' neg = 0;'
    r='template <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[BB]; '+(vv+' '+nn if ini[0]=='V' else nn+' '+vv)+' s->setMark(255); int n = s->read(buf, 255); if ('+o+') { int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); } '+E[e]+' }\n'
    x=s[:i]+r+s[j:]
    x=x.replace('[BB]','['+bb+']').replace('(&b)[255]','(&b)[%s]'%bb)
    x=x.replace('long long& out',vt+'& out').replace('char& neg',nt+'& neg')
    fs.append(x); nm.append((e,vt,nt,ini,bb,o))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I),[y for y in I if re.match(r'b(eq|ne)-',y)],[y for y in I[60:86] if y.startswith('li ')])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
open(S+'/c9f.cpp','w').write(fs[R[0][1]])
