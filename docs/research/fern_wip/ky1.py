# 00e5533c with the constants as arrays
from hv1 import *; from pm import PM2 as A; import itertools
s=A+'''struct SP { u32 z[8]; float m_32; void f(void*, void*, void*, W* a, void*, W* b) const; };
DD
void SP::f(void*, void*, void*, W* a, void*, W* b) const { BODY }
// as ._ZNK2SP1fEPvS0_S0_P1WS0_S2_ 00e5533c
'''
init('00e5533c',s.replace('BODY','').replace('DD','')); J=[]
ID={'f':'extern const float id_[16] __asm__("lbl_0157d290"); extern const float o1_[4] __asm__("lbl_012202a0");|((const W*)id_)[%d]','fi':'extern const float id_[16] __asm__("lbl_0157d290"); extern const float o1_[4] __asm__("lbl_012202a0"); static inline const M3& I() { return *(const M3*)id_; }|I().col(%d)','w':'extern const Tf4 id_ __asm__("lbl_0157d290"); extern const float o1_[4] __asm__("lbl_012202a0");|id_.col(%d)','wi':'extern Tf4 id_ __asm__("lbl_0157d290"); extern const float o1_[4] __asm__("lbl_012202a0");|id_.col(%d)'}
X=['const V4 s = sp(t); o.q = vec_madd(s, b.q, vec_madd(vec_sub(O1, s), a.q, ZERO()));','const V4 s = sp(t); o.q = vec_madd(vec_sub(O1, s), a.q, ZERO()); o.q = vec_madd(s, b.q, o.q);','const V4 s = sp(t); const V4 A_ = a.q, B_ = b.q; o.q = vec_madd(s, B_, vec_madd(vec_sub(O1, s), A_, ZERO()));','const V4 s = sp(t); const V4 m = vec_sub(O1, s); const V4 x = vec_madd(m, a.q, ZERO()); o.q = vec_madd(s, b.q, x);']
for (a,(k,v)),(b,x),(c,o1),tt in itertools.product(enumerate(ID.items()),enumerate(X),enumerate(['(*(const V4*)o1_)','one_()']),range(3)):
  dd,i=v.split('|')
  t=['m_32','t','m_32'][tt]
  for z in range(3):
    bd='const float t = m_32; ' if tt==1 else ''
    l=[('a[0]',0),('a[1]',1),('b[0]',2),('b[1]',3)]
    if z==1: l=[('((M3*)a)->a',0),('((M3*)a)->col(1)',1),('((M3*)b)->a',2),('((M3*)b)->col(1)',3)]
    if z==2: bd+='const Tf4& i4 = (const Tf4&)id_; '
    bd+=''.join('lp(%s, %s, %s, %s); '%(q,(i%k_) if z<2 else ('i4.col(%d)'%k_),q,t) for q,k_ in l)
    J.append((s.replace('DD',dd+' static inline void lp(W& o, const W& a, const W& b, %s t) { '%('float' if tt<2 else 'const float&')+x.replace('O1',o1)+' }').replace('BODY',bd),(k,b,c,tt,z)))
print(len(J)); ev(J,out='hp/ky1',top=5); raw(open(S+'/hp/ky1.cpp').read(),n=0,m=50)
