import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9g.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
PI0='int i = 0; neg = 0; if (b[0] == \'+\') { i = 1; } else if (b[0] == \'-\') { i = 1; neg = 1; }'
assert PI0 in s
PI=[PI0,"int i; if (b[0] == '+') { i = 1; neg = 0; } else if (b[0] == '-') { i = 1; neg = 1; } else { i = 0; neg = 0; }","neg = 0; int i = 0; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; neg = 1; }","char g = 0; int i = 0; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = 1; } neg = g;","int i = 0; char g = 0; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = 1; } neg = g;","int i = 0; neg = 0; if (b[0] == '+') { i++; } else if (b[0] == '-') { neg = 1; i++; }","int i = 0; bool g = false; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = true; } neg = g;"]
SG=['Rd* s','Rd* const s','Rd& s_','Is* t_','hk<Rd>']
fs=[];nm=[]
for pi,sg,sg2,ne,dv in itertools.product(range(7),range(4),range(4),(0,1,2),(0,1)):
    x=s.replace(PI0,PI[pi])
    def ch(x,k,fn,a):
        if k==1: return x.replace(fn+'(Rd* s',fn+'(Rd* const s')
        if k==2: return x.replace(fn+'(Rd* s',fn+'(Rd& s_').replace
        return x
    for k,fn,call in ((sg,'eat','eat('),(sg2,'ri','ri(')):
        if k==1: x=x.replace(fn+'(Rd* s',fn+'(Rd* const s')
        if k==2: 
            a=x.index(fn+'(Rd* s'); b=x.index('\n',a); l=x[a:b].replace('(Rd* s','(Rd& s_',1).replace('s->','s_.').replace('eat(s)','eat(&s_)'); x=x[:a]+l+x[b:]
        if k==3 and fn=='eat':
            a=x.index(fn+'(Rd* s'); b=x.index('\n',a); l=x[a:b].replace('(Rd* s) {','(Rd* s_) { Rd* s = s_;',1); x=x[:a]+l+x[b:]
        if k==3 and fn=='ri':
            a=x.index(fn+'(Rd* s'); b=x.index('\n',a); l=x[a:b].replace('(Rd* s, T& out) {','(Is* t_, T& out) { Rd* s = t_->s;',1); x=x[:a]+l+x[b:]
    if sg==2: x=x.replace('eat(s);','eat(*s);').replace('eat(&s_)','eat(s_)')
    if sg2==2: x=x.replace('ri(t->s,','ri(*t->s,')
    if sg2==3: x=x.replace('ri(t->s,','ri(t,')
    if ne==1: x=x.replace('if (__builtin_expect(neg, 1))','if (neg)')
    if ne==2: x=x.replace('if (__builtin_expect(neg, 1)) v = -v; out = (T)v;','out = (T)(neg ? -v : v);')
    if dv: x=x.replace('U8 v = 0;','U8 v; v = 0;')
    fs.append(x); nm.append((pi,sg,sg2,ne,dv))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I),[y for y in I if re.match(r'b(eq|ne)-',y)])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:8]: print(r,nm[r[1]])
for c,n in ((0,7),(1,4),(2,4),(3,3)): print(c,[(k,[r[0] for r in R if nm[r[1]][c]==k][0]) for k in range(n)])
print([x for x in swd.ERR][:1])
open(S+'/c9h.cpp','w').write(fs[R[0][1]])
