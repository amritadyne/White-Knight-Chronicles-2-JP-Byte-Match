"01037570 wide double"
import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n674 import *; import n672; from n672 import RS
a='01037570'
R=lambda h:h.replace('  Bs& operator=(const Bs& s)',RS+'  Bs& operator=(const Bs& s)').replace('  '+AI+'Bs& operator=(const Bs& s)',RS+'  '+AI+'Bs& operator=(const Bs& s)')
X='''extern "C" double sto_A(const char* s, char** e, int p, int* err) __asm__("fn_00ba5830");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_A(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }'''
C={'0':"if (s.at(0) < Z || Z + 9 < s.at(0)) { t.appendi(1, '-'); k = 1; }",'1':"if (s.at(0) < Z || s.at(0) > Z + 9) { t.appendi(1, '-'); k = 1; }",'2':"if (Z <= s.at(0) && s.at(0) <= Z + 9) ; else { t.appendi(1, '-'); k = 1; }"}
def bd(z,c,l,o):
  zz="%s Z = mk('0', cv); "%z; t='Bs<char> t; '; r='t.reserve(s.size()); '
  h={'0':zz+t+r,'1':t+zz+r,'2':t+r+zz}[o]
  return "Bs<E> s = getm(f, l, i, io); if (f.eq(l)) *st |= 1; if (s.size() == 0) *st |= 2; else { "+h+'u32 k = 0; '+C[c]+' for (; k < s.size(); ++k) t.appendi(1, (char)(%s)); '%l+'const char* b = t.my(); char* ep; int er = 0; double x = sto_A(b, &ep, 0, &er); if (ep == b || er != 0) *st |= 2; else v = x; } return f;'
if __name__=='__main__':
  J=[]
  for z in ('E','const E&','const E'):
   for c in C:
    for ln,l in {'0':"s.at(k) - Z + '0'",'1':"'0' + (s.at(k) - Z)",'2':"s.at(k) + '0' - Z"}.items():
     for o in '012':
      for dv in 'jk':
       t,sy=mk(a,'u16','01034b60','double&',bd(z,c,l,o),h=R(DV[dv]),X=X); J.append((t,z[-2:]+c+ln+o+dv))
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:14],str(r[-1])[:200]); open(S+'/mg_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/mg_%s.sy'%a,'w').write(sy)
