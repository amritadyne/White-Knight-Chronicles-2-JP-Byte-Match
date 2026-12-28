import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n770; from n770 import *
n770.IT=I0[:ii]+n670.EQ+I0[ii:]
PD=lambda n: ' u32 q_ = m_r; '+'q_ = q_ * 3 + 1; '*n
def f0(cmp,pk):
  def f(t):
    t=t.replace('eqx(','eq(')
    if cmp==1: t=re.sub(r"\*f == (mk\('.', cv\))",r"({ E a_ = *f; a_ == \1; })",t)
    if cmp==2: t=re.sub(r"\*f == (mk\('.', cv\))",r"eqc(*f, \1)",t).replace('struct Ng_A','static inline bool eqc(const E& a, const E& b) { return a == b; }\nstruct Ng_A',1)
    if cmp==3: t=re.sub(r"\*f == (mk\('.', cv\))",r"eqc(*f, \1)",t).replace('struct Ng_A','static inline bool eqc(E a, E b) { return a == b; }\nstruct Ng_A',1)
    t=t.replace('E peek() const { int m;','E peek() const { int m; '+(('int q_ = got; '+'q_ = q_ * 3 + 1; '*pk) if pk else ''))
    return t
  return f
O2=OO.replace('FILLG 1','FILLG 2')
OQ={'J':O2+'#define XS_DTJ\n#define XS_TIDY_CALL\n','K':O2+'#define XS_DTK\n#define XS_TIDY_CALL\n','D':O2+'#define XS_DTD\n#define XS_TIDY_CALL\n','k':OO+'#define XS_DTK\n#define XS_TIDY_CALL\n','d':OO+'#define XS_DTD\n#define XS_TIDY_CALL\n'}
if __name__=='__main__':
  J=[]
  for on,o in OQ.items():
    for c in range(4):
      for pk in (0,4,10): J.append((mk4(o,f0(c,pk)),on+'%d,%d'%(c,pk)))
  r=shape(A,SY,J,['-O2']); print([x[:2] for x in r][:14],r[-1]); open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
