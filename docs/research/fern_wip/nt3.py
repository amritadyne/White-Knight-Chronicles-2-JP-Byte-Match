import nt2; from nt2 import *
F.clear()
z+='''static inline u32 l3(int n) { u32 r = 0; if (n) r = 2; return r; }
static inline u32 l4(bool b) { return b ? 2 : 0; }
static inline u32 l5(int n) { return (u32)(bool)n * 2; }
static inline u32 l6(int n, int k) { return (n != 0) * 2 + k; }
struct Bf { u32 a:1; };
'''
X=['(g.n2320 != 0) * 2 + 1','(u32)(g.n2320 != 0) * 2 + 1','l3(g.n2320) + 1','l4(g.n2320 != 0) + 1','l5(g.n2320) + 1','l6(g.n2320, 1)','(u8)((g.n2320 != 0) << 1) + 1','((u32)(bool)g.n2320 << 1) + 1','(g.n2320 ? 2u : 0u) + 1u','1 + ((g.n2320 != 0) << 1)','2 * !!g.n2320 + 1','(!!g.n2320 << 1) + 1','((g.n2320 != 0) & 1) * 2 + 1','(u8)(((u8)(g.n2320 != 0) << 1) + 1)','(g.n2320 == 0 ? 0 : 1) * 2 + 1']
for e in X:
    e0=e.replace(', 1)',', 0)').replace(' + 1u','').replace(' + 1','').replace('1 + ','')
    C('00b7f868','i',z+'void f(int ev) { if (ev == 0) { u64 a = fn_0105ac08(%s); u64 b = fn_0105ac08(%s); %sg.n2320++; %s} else if (ev == 1) { if (!g.b32) g.fl((void*)2000); } }'%(e0,e,FD[0],LP[0]))
    C('00b7f868','i',z.replace('fn_0105ac08(u32)','fn_0105ac08(u8)')+'void f(int ev) { if (ev == 0) { u64 a = fn_0105ac08(%s); u64 b = fn_0105ac08(%s); %sg.n2320++; %s} else if (ev == 1) { if (!g.b32) g.fl((void*)2000); } }'%(e0,e,FD[0],LP[0]))
if __name__=='__main__': r=par('00b7f868',F['00b7f868'],90); print([(x[0],x[2][-7:-4]) for x in r])
