import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n900 import *
YR=yn(NA).replace('2Bs','7stub_Bs')
def rp(*p):
  def f(t):
    for a,b in p: assert a in t,a; t=t.replace(a,b)
    return t
  return f
def ap(*fs):
  def f(t):
    for x in fs: t=x(t)
    return t
  return f
IT="struct It { const E* p; It(const E* q) : p(q) {} It(const It& o) : p(o.p) {} const E& operator*() const { return *p; } It& operator++() { ++p; return *this; } It operator+(int n) const { It t(*this); t += n; return t; } It& operator+=(int n) { p += n; return *this; } It operator-(int n) const { It t(*this); t += -n; return t; } };\n"
IT2=IT.replace("It(const It& o) : p(o.p) {} ","")
def it(I,byv='It p'): return lambda t:t.replace('struct Oi_A {',I+'struct Oi_A {',1)
def pad(n): 
  ln='\n#define P1_ x = x * 3 + (x >> 1);\nstatic inline __attribute__((always_inline)) void pad_(u32 x) { %s }\n'%('P1_ '*n)
  return lambda t:t.replace('struct Mw_A {',ln+'struct Mw_A {',1).replace('  const E e0 =','  pad_(neg);\n  const E e0 =',1) if n else t
CA=rp(('struct Pt {','static Bs<E>& asn_(Bs<E>* t, const Bs<E>& s, u32 o, u32 n) __asm__("fn_00bce330");\nstruct Pt {'),('sg.assign(p->ns(), 0, (u32)-1)','asn_(&sg, p->ns(), 0, (u32)-1)'),('sg.assign(p->ps(), 0, (u32)-1)','asn_(&sg, p->ps(), 0, (u32)-1)'))
PQ={ 'E':dict(), 'It':dict(f=it(IT),ib='my()',itp='It p'), 'I2':dict(f=it(IT2),ib='my()',itp='It p'), 'Ir':dict(f=ap(it(IT2),rp(('sg.IB + 1','It(sg.IB) + 1'),('v.IB + v.size() - fd','It(v.IB + v.size()) - fd'))),ib='my()',itp='It p')}
def g(k,f=lambda t:t,opt=OPN):
  d=dict(PQ[k]); f0=d.pop('f',lambda t:t); return gen(opt=opt,f=ap(f0,CA,f),**d)
if __name__=='__main__':
  J=[(g(k,ap(pad(n),x),o+OPN),'%s,%d,%s,%s'%(k,n,xn,o[8:14])) for k in PQ for n in (0,20) for xn,x in (('0',rp()),('fi',rp(('u32 fd = p->fd();','int fd0 = p->fd(); u32 fd = fd0;'))),('ng',rp(('  const Bs<char> g =','  Bs<char> g =')))) for o in ('','#define XS_AI __attribute__((always_inline))\n')]
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
