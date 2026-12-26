import nt2; from nt2 import *
F.clear()
E1=['g.n2320 == 0 ? A : B','!g.n2320 ? A : B','g.n2320 != 0 ? B : A','(bool)g.n2320 ? B : A','g.n2320 == 1 ? B : A','(g.n2320 & 0xffffffff) ? B : A','!(g.n2320 == 0) ? B : A','sel(g.n2320, B, A)','sel2(g.n2320, A, B)','sel3(g.n2320, B, A)','sel4(g.n2320, B, A)','sel5(!g.n2320, A, B)','sel6(g.n2320, B, A)']
z+='''static inline u32 sel(int c, u32 a, u32 b) { return c ? a : b; }
static inline u32 sel2(int c, u32 a, u32 b) { if (c == 0) return a; return b; }
static inline u32 sel3(int c, u32 a, u32 b) { u32 r = b; if (c) r = a; return r; }
static inline u32 sel4(int c, u32 a, u32 b) { u32 r = a; if (!c) r = b; return r; }
static inline u32 sel5(bool c, u32 a, u32 b) { if (c) return a; else return b; }
static inline u32 sel6(bool c, u32 a, u32 b) { if (c) return a; else return b; }
'''
for e in E1:
  for nt in ('int','u32','bool4'):
   for fp in ('u32','int'):
    zz=z.replace('int n2320',nt+' n2320') if nt!='bool4' else z
    if nt=='bool4': zz=zz.replace('u64 fn_0105ac08','s64 fn_0105ac08')
    ty='u64'
    C('00b7f868','i',zz.replace('fn_0105ac08(u32)','fn_0105ac08(%s)'%fp)+'void f(int ev) { if (ev == 0) { u64 a = fn_0105ac08(%s); u64 b = fn_0105ac08(%s); %sg.n2320++; %s} else if (ev == 1) { if (!g.b32) g.fl((void*)2000); } }'%(e.replace('A','0').replace('B','2'),e.replace('A','1').replace('B','3'),FD[0],LP[0]))
if __name__=='__main__': r=par('00b7f868',F['00b7f868'],30); print([(x[0],x[2][-7:-4]) for x in r][:40])
