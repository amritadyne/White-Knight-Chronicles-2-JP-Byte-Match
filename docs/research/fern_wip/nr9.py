import re,itertools; from ng5 import *
from np7 import sc
from par import par
import sweep
F.clear()
H='#include "wkc2.h"\n'+SA+sc(1)+sc(2)+sc(3)+'''
struct Ma { u32 p, r, s, a; u64 k; int f; u32 pad; char n[8]; };
struct Ca { u32 s; int f; u64 k; char n[8]; };
struct Aa { Aa() __asm__("fn_00bc8050"); ~Aa() __asm__("fn_00bc8080"); };
struct Bb { Bb() __asm__("fn_00bc8060"); ~Bb() __asm__("fn_00bc8070"); };
struct Pool { u32 z[73]; Pool() __asm__("fn_00b89760"); ~Pool() __asm__("fn_00b89cb4"); };
'''
P=[]
def mk(ord_,guard,gt,ex):
    s=H
    b='Ma ma; ma.p = 2; ma.r = 32; ma.s = 512; ma.a = 8192; ma.k = 0; ma.f = 0; ma.n[0] = 0; sc2((u32)&mx, (u32)&ma, 100); Ca ca; ca.s = 512; ca.k = 0; ca.f = 0; ca.n[0] = 0; sc3((u32)&cv, mx, (u32)&ca, 105);'
    if ex: b='mi(&mx); ci(&cv, mx);'; s+='static inline int mi(u32* m) { Ma ma; ma.p = 2; ma.r = 32; ma.s = 512; ma.a = 8192; ma.k = 0; ma.f = 0; ma.n[0] = 0; return sc2((u32)m, (u32)&ma, 100); }\nstatic inline int ci(u32* c, u32 m) { Ca ca; ca.s = 512; ca.k = 0; ca.f = 0; ca.n[0] = 0; return sc3((u32)c, m, (u32)&ca, 105); }\n'
    s+='struct Gg { u32 z0; u32 cv, mx; u32 z1[17]; Pool p80, p372; u32 z2[392]; inline Gg() { %s } inline ~Gg() { sc1(mx, 101); sc1(cv, 106); } };\n'%b
    s+='template<class T> struct Ts { static T* v; }; %s T* Ts<T>::v = fz();\n'%'template<class T>' if guard==1 else 'inline u32 fz() { return 0; }\ntemplate<class T> struct Ts { static u32 v; }; template<class T> u32 Ts<T>::v = u32(T());\n' if guard==2 else 'struct Zz { u32 v; inline Zz() : v(0) {} };\ntemplate<class T> struct Ts { static Zz v; }; template<class T> Zz Ts<T>::v;\n'
    s+=ord_+'\n'
    s+='u32 use() { return *(u32*)&Ts<int>::v + *(u32*)&Ts<char>::v; }\n'
    return s
for o in ('static Aa a; static Bb b; Gg g;','Aa a; Bb b; Gg g;','static Aa a; static Bb b; static Gg g; Gg* gp() { return &g; }'):
  for g in (0,2):
    for ex in (0,1): P.append(mk(o,g,0,ex))
if __name__=='__main__':
  L=[(i,p.replace('// as','//')+'// as ._Z41__static_initialization_and_destruction_0ii 00b7a798\n') for i,p in enumerate(P)]
  par('00b7a798',L,90)
