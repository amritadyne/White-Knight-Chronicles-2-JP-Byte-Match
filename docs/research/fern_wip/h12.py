from h11 import *
import h2
bc=ap(uf('c','c','0','a','-1')(h2.b) if 0 else h2.b,HL,rp((DG,DF['h'])),EZ['nc'])
i0=bc.index("static inline const Ct_%s& ufc_"%A); i1=bc.index("static inline It ene("); c0=bc.index("  static u32 cat("); c1=bc.index("extern Id id_")
j0=b0.index("static inline const Ct_%s& ufc_"%A); j1=b0.index("static inline It ene("); d0=b0.index("  static u32 cat("); d1=b0.index("extern Id id_")
bc=bc[:c0]+b0[d0:d1]+bc[c1:i0]+b0[j0:j1]+bc[i1:]
DC='template <> inline Bs<char>::~Bs() { tidy(true, 0); }'
def dc(n): return rp((DC,'template <> inline Bs<char>::~Bs() { %s%stidy(true, 0); }'%('u32 q_ = m_n; ' if n else '',''.join('q_ = q_ * %d + 1; '%(3+i%20) for i in range(n)))))
CB='virtual ~Cb_01034b60() {}'; LK='struct Lk {'
def ws(n,k): return rp((CB,'virtual ~Cb_01034b60() { %s}'%('wst_(m_4); '*k)),(LK,'static inline __attribute__((always_inline)) void wst_(u32 q_) { '+''.join('q_ = q_ * %d + 1; '%(3+i%20) for i in range(n))+'}\n'+LK))
if __name__=='__main__':
  ev([(ap(bc,dc(d)),'d%d'%d) for d in (0,30,60)]+[(ap(bc,dc(d),ws(50,k)),'d%dk%d'%(d,k)) for d in (30,60) for k in range(4,164,4)],out='gw12')
