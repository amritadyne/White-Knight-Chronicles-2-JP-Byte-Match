import sys; C7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from fz import *; import fv
a='00c0bee0'; s0=open(C7[0]).read(); T=bat.target(a); i=s0.index('struct resource_ref {'); j=s0.index('};',i)+2
A='a = o.a; b = o.b; c = o.c; d = o.d; q = o.q;'
ST={'o':s0[i:j],'oc':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; resource_ref() {} resource_ref(const resource_ref& o) { %s } resource_ref& operator=(const resource_ref& o) { %s return *this; } };'%(A,A),
'oi':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; resource_ref() {} resource_ref(const resource_ref& o) : a(o.a), b(o.b), c(o.c), d(o.d), q(o.q) {} resource_ref& operator=(const resource_ref& o) { %s return *this; } };'%A,
'os':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; void set(const resource_ref& o) { %s } resource_ref& operator=(const resource_ref& o) { set(o); return *this; } };'%A,
'ov':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; resource_ref& operator=(resource_ref o) { %s return *this; } };'%A,
'p':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; void set(const resource_ref& o) { %s } };'%A}
SG='const resource_ref& value, bool grow) {'; assert SG in s0
RZ='resource_ref v = none; return init(group, n, v, grows);'; assert RZ in s0
SGS=[SG,'resource_ref value, bool grow) {','const resource_ref value, bool grow) {','resource_ref& value, bool grow) {']
SS=['none = value;','none.a = value.a; none.b = value.b; none.c = value.c; none.d = value.d; none.q = value.q;','resource_ref w = value; none = w;','const resource_ref& w = value; none = w;','resource_ref* w = &none; *w = value;','none.a = value.a, none.b = value.b, none.c = value.c, none.d = value.d, none.q = value.q;']
RS7=[RZ,'return init(group, n, none, grows);','const resource_ref v = none; return init(group, n, v, grows);','resource_ref v(none); return init(group, n, v, grows);','int id = group; resource_ref v = none; bool g = grows; return init(id, n, v, g);','resource_ref v; v = none; return init(group, n, v, grows);']
J=list(itertools.product(ST,SGS,SS,RS7))
def g(z):
    n,(k,sg,ss,rz)=z; s=(s0[:i]+ST[k]+s0[j:]).replace(SG,sg).replace('none = value;',ss,1).replace(RZ,rz)
    r=compf('00bd4e7c',n,s,['-O2'])
    if isinstance(r,str): return (9999,0,0,k)
    d=bat.sc(T,r[1]); u=''.join(r[1][240:300]).count('17,31,31')
    if d<41: open(S+'/inf_%03d.cpp'%d,'w').write(s)
    return (d,len(r[1]),u,k,sg[:20],ss[:30],rz[:40])
with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,enumerate(J)))
R.sort(key=lambda r:r[0]); print(a,len(T),len(R)); [print(*r) for r in R[:6]]; print('with bits'); [print(*r) for r in [r for r in R if r[2]][:6]]
