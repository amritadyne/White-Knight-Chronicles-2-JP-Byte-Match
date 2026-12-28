import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n905 import *
UF="else { pf = ps; ps_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }"
UU={'0':rp(),
'm':rp((UF,"else { pf = ps; ps_A = ps; Fb* m = (Fb*)pf; m->inc(); fn_00bb0aa8(m); }")),
'm2':rp((UF,"else { pf = ps; ps_A = ps; Fb* m = (Fb*)ps; m->inc(); fn_00bb0aa8(m); }")),
'v':rp((UF,"else { pf = ps; ps_A = ps; ((Fb*)pf)->inc(); ((Fb*)pf)->reg(); }"),("Fb* dec()","void reg() { fn_00bb0aa8(this); } Fb* dec()"),('struct Fb {','extern "C" void fn_00bb0aa8(const void* f);\nstruct Fb {')),
'e':rp(("if (pf != 0) ; else if (ps != 0) pf = ps; else if (Fc_A::cat(&ps) == (u32)-1) ; "+UF,"if (pf == 0) { if (ps != 0) pf = ps; else if (Fc_A::cat(&ps) == (u32)-1) ; "+UF+" }")),
'f':rp(("return *(const Mb_A*)pf;\n}\nstruct Mw","return (const Mb_A&)*pf;\n}\nstruct Mw")),
'g':rp(("return *(const Mb_A*)pf;\n}\nstruct Mw","return *(const Mp_A*)pf;\n}\nstruct Mw")),
}
CT={'0':rp(),'nb':rp(("int x[8]; char m_40;","int x[8]; bool m_40;")),'na':rp(("*p = new Fc_A; return 4;","*p = new Fc_A(0); return 4;")),'nn':rp(("if (p != 0 && *p == 0) *p = new Fc_A;","if (*p == 0) *p = new Fc_A;")),
'c1':rp((" : Mb_A(r), m_40(i) {"," : Mb_A(r) { m_40 = i;")),'c2':rp(("Fb(u32 r) : m_4(r) {}","Fb(u32 r) { m_4 = r; }"))}
SZ={'0':rp(),'a':rp(("(0 < fd ? 1 : 0)","(fd != 0 ? 1 : 0)")),'k':rp(("u32 n = 0; u32 k;","u32 n = 0, k;")),'k2':rp(("bool adj = false; u32 n = 0; u32 k;","u32 k; u32 n = 0; bool adj = false;")),'k3':rp(("bool adj = false; u32 n = 0; u32 k;","u32 n = 0; bool adj = false; u32 k;"))}
if __name__=='__main__':
  J=[]
  for u in UU: J.append((mk(B,O2,ap(BB,UU[u])),'u'+u))
  for u in CT: J.append((mk(B,O2,ap(BB,CT[u])),'t'+u))
  for u in SZ: J.append((mk(B,O2,ap(BB,SZ[u])),'z'+u))
  for d in ('XS_DTJ','XS_DTK','XS_DTD','XS_DTIN','XS_LENT','XS_FILLT','XS_AI __attribute__((always_inline))','XS_SYS'): J.append((mk(B,'#define '+d+'\n'+O2,BB),'o'+d[:8]))
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r][:40]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
