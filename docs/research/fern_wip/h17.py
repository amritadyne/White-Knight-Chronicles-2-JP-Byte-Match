from h11 import *
c0_=ap(b0,rp((TD,'template <> inline Bs<signed char>::~Bs() { }')))
GDS='struct Gs { Bs<signed char>& s; const bool& n; Gs(Bs<signed char>& a, const bool& b) : s(a), n(b) {} ~Gs() { if (n) s.tidy(true, 0); else Tr<signed char>::tidy(&s, true, 0); } };\n'
GDV='struct Gs { Bs<signed char>* s; const bool* n; Gs(Bs<signed char>* a, const bool* b) : s(a), n(b) {} ~Gs() { if (*n) s->tidy(true, 0); else Tr<signed char>::tidy(s, true, 0); } };\n'
GDW='struct Gs { Bs<signed char>& s; bool n; Gs(Bs<signed char>& a) : s(a), n(false) {} ~Gs() { if (n) s.tidy(true, 0); else Tr<signed char>::tidy(&s, true, 0); } };\n'
DEC="      Bs<signed char> g = p->gr();\n"; EN="      break; }\n    case ' ':"
SP="struct Mb { u32 a;"
def hk(gd,decl,end): return rp((SP,gd+SP),(DEC,DEC+decl),(EN,end+EN))
HK={'r':hk(GDS,"      bool nx = false; Gs gg(g, nx);\n","      nx = true;\n"),'p':hk(GDV,"      bool nx = false; Gs gg(&g, &nx);\n","      nx = true;\n"),'w':hk(GDW,"      Gs gg(g);\n","      gg.n = true;\n")}
if __name__=='__main__':
  ev([(ap(c0_,HK[k],F[f]),k+f) for k in HK for f in ('0','p','pp','r1','r2','v','vr')],out='gw17')
  raw(open(S+'/gw17.cpp').read(),m=100)
