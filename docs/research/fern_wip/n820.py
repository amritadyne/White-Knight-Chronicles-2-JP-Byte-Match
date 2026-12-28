"num_get<char>::do_get(bool) 01048660"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n790 import *; import n760
AB='01048660'; YB='_ZNK11Ng_010486606do_getE11Ii_01048660S0_R3IosRiRb'
q=open(S+'/qout_landed/sg_0104e458.cpp').read(); GLF=q[q.index('static inline int gl('):q.index('struct Iob_')].replace('_0104e458','_A'); QIT=q[q.index('struct Sb_0104e458'):q.index('static inline int gl(')].replace('_0104e458','_A')
def wb(o,uf='c',gl=GLF,it=QIT,f=lambda t:t,s0='Bs<E> s(1, 0); s += p.fn(); s += (E)0; s += p.tn();',n=0):
  t=n760.mk3(o,LO=LO5,s0=s0); h=n760.hd('n == (u32)-1 || (u32)-1 - m_n <= n').replace('_A','_0103f628'); assert h in t
  t=t.replace(h,'#include "wkc2_xstring.h"').replace('typedef u16 E;','typedef char E;').replace('0103f628','A')
  i=t.index('struct Sb_A'); j=t.index('struct Pf_A'); t=t[:i]+it+gl+t[j:]
  t=re.sub(r'extern const Pf_A& uf_A.*\n',UFS[uf],t); t=re.sub(r'int gl_A\(.*\n','',t).replace('fn_0103d110','fn_01045e98').replace('gl_A(','gl(')
  t=t.replace('struct Pf_A : Fb {','extern u32 idc_A;\n'+UF+'struct Pf_A : Fb { u32 z[4]; Pf_A(u32 r = 0) : Fb(r) { Li i("C"); in(i); } virtual ~Pf_A(); void in(const Li& l) __asm__("fn_01042f04"); static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Pf_A; return 4; }')
  t=t.replace('struct Fb { u32 m_4; virtual ~Fb();','struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); void operator delete(void* p) { fn_00bada68(p); }').replace('extern "C" void fn_00bb0aa8','extern "C" void fn_00bb0aa8')
  t=t.replace('idc_A','g_01552cd8').replace('id_A','g_0155711c').replace('sv_A','g_01557124').replace('void operator delete(void*) throw() __asm__("fn_00bada68");\n','')
  if n:
    a='Ii_A Ng_A::do_get'; t=t.replace(a,DF+'static inline __attribute__((always_inline)) void pad_(u32 x) { '+mkpad.stm(n)+' }\n'+a,1).replace('  int an = -1;\n','  int an = -1;\n  pad_((u32)&st);\n',1)
  t=re.sub(r'(// as \.)\S+ \S+',r'\1%s %s'%(YB,AB),t)
  return re.sub(r'_A(?![A-Z])','_'+AB,f(t))
import mkpad; from n772 import DF
OB='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILLG 1\n#define XS_APS\n'
if __name__=='__main__':
  J=[(wb(OB+d+'#define XS_TIDY_CALL\n',n=n),k+str(n)) for k,d in (('T',''),('J','#define XS_DTJ\n'),('j','#define XS_DTJ\n#define XS_TDW 3\n')) for n in (0,150,300)]
  r=shape(AB,YB,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AB,'w').write(J[r[0][2]][0])
