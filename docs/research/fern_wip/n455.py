import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w61.cpp').read(); x='_01026c7c'
A='Fz_01026c7c fp; fp.s.b = p.fp.s.b; fp.a = p.fp.a; fp.s.w = p.fp.s.w; fp.s.a = p.fp.s.a; int off = p.off;'; assert A in b
J=[(b,'b')]
def v(n,s,*ab): 
  t=b.replace(A,s)
  for u,w in ab: assert u in t,u; t=t.replace(u,w)
  J.append((t,n))
G='struct Ps_01026c7c { '
g1='Fz@ sp() const { return fp; } operator int() const { return off + fp.a; } '.replace('@',x)
g2='Fz@ sp() const { return fp; } operator int() const { return off; } '.replace('@',x)
g3='const Fz@& sp() const { return fp; } operator int() const { return off + fp.a; } '.replace('@',x)
Fi=['Fz@ fp = p.sp(); int off = (int)p - fp.a;','Fz@ fp = p.sp(); int off = (int)p;','Fz@ fp; fp = p.sp(); int off = (int)p - fp.a;','Fz@ fp(p.sp()); int off = p.off;','Fz@ fp = p.sp(); int off = (int)p - (int)(fp.a);','int off = (int)p; Fz@ fp = p.sp(); off -= fp.a;']
mb=[('s',[]),('cc',[('struct Mb@ { u32 w; u16 a, b; };'.replace('@',x),'struct Mb@ { u32 w; u16 a, b; Mb@() {} Mb@(const Mb@& o) : w(o.w), a(o.a), b(o.b) {} Mb@& operator=(const Mb@& o) { w = o.w; a = o.a; b = o.b; return *this; } };'.replace('@',x))]),('u6',[('struct Mb@ { u32 w; u16 a, b; };'.replace('@',x),'struct Mb@ { u32 w; u16 a; u16 b; };'.replace('@',x))]),('nst',[('struct Fz@ { int a; Mb@ s; };'.replace('@',x),'struct Fz@ { long long q[0]; int a; Mb@ s; };'.replace('@',x))])]
for i,f in enumerate(Fi):
  for j,g in enumerate((g1,g2,g3)):
    for n,m in mb: v((i,j,n),f.replace('@',x),(G,G+g),*m)
for q in itertools.permutations(['fp.s.b = p.fp.s.b;','fp.a = p.fp.a;','fp.s.w = p.fp.s.w;','fp.s.a = p.fp.s.a;']): v(''.join(z[-2] for z in q),'Fz_01026c7c fp; '+' '.join(q)+' int off = p.off;'); v('o'+''.join(z[-2] for z in q),'Fz_01026c7c fp; int off = p.off; '+' '.join(q))
s='_ZN11Fb_01026c7cIcE7seekposE11Ps_01026c7ci'
r=run('01026c7c',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r][:14]); open(S+'/w62.cpp','w').write(J[r[0][2]][0])
