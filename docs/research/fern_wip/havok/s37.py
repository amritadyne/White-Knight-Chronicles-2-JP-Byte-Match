from s31x import *
from so import *
import sys; w=sys.argv[1]
if w=='1':
  solve('00dbcac4','_ZN2Ga2clER2Ow','''/* cleanup of the GSK agent with a manifold or a collection cache */
struct Mg; struct Ow; struct Ds;
struct Mf { u32 z[17]; void cu(Mg* m, Ow& o) __asm__("fn_00eb4f38"); }; 
extern "C" void c1(<P1> m, Mg* g, Ow& o) __asm__("fn_00eb4f38"); extern "C" void c2(<P1> m, Ds* d, Mg* g, Ow& o) __asm__("fn_00e7c760");
struct Rf { virtual ~Rf(); u32 m_4; };
struct Ga : Rf { Mg* m_8; u32 z[9]; Mf m_48; Ds* m_116; hkBool m_120; void cl(Ow& o); };
void Ga::cl(Ow& o) { <BD> }''',
  P1=['Mf&','Mf*'],OT=['Ow&'],
  BD=['if (m_120) c1(<A>m_48, m_8, o); else c2(<A>m_48, m_116, m_8, o); delete this;','if (m_120) { c1(<A>m_48, m_8, o); delete this; } else { c2(<A>m_48, m_116, m_8, o); delete this; }','if (m_120) { c1(<A>m_48, m_8, o); delete this; return; } c2(<A>m_48, m_116, m_8, o); delete this;','Mf& f = m_48; if (m_120) c1(<B>f, m_8, o); else c2(<B>f, m_116, m_8, o); delete this;'],A=['','&'],B=['','&'])
