import nu2; from nu2 import *
F.clear()
z='#include "wkc2.h"\n'+SA+sc(1)+'''extern "C" { void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6b7a8(void*); void* memset(void*, int, unsigned long); }
extern char co[] __asm__("lbl_01552ac0");
'''+ASS+'''struct Md { u8 res, scan, conv, asp; u8 z[2]; u16 rr; };
struct Di { u8 port, cs; u16 lat; u8 n, st, rng, z[5]; u16 col[8]; float gam; Md m[32]; u8 ksv[32][5]; u8 z4[4]; u32 cnt; };
struct Rs { u16 w, h; };
struct Cf { u8 res, fmt, asp; u8 z[9]; u32 pitch; };
struct St { u8 state, cs; u8 z[6]; Md dm; };
struct C { int w0; u32 w4, w8; char z[16]; bool b28; u16 w, h; };
extern "C" { int fn_0105adc8(u32, u32, Di*); int fn_0105ae08(u32, Rs*); int fn_0105ada8(u32, Cf*, void*, u32); int fn_0105ade8(u32, u32, St*); }
'''
FILE='"d:/project/PS3/lv5lib/level5_lib310/engine/build_mxlib/mxlib/source/mx_renderengine.cpp"'
import classgen
_o=classgen.Original()
FILE='"%s"'%_o.read(0x120d7b8,200).split(b'\0')[0].decode(); MSG=_o.read(0x120da28,200).split(b'\0')[0].decode()
FLE='fn_00c61740(fn_00c61740(fn_00c61740(ASS("0", %s, 166), "-->"), "%s"), "\\n"); for (;;) {} '%(FILE,MSG)
TAB=['const u8 t[4] = { 1, 2, 5, 4 }; ','u8 t[4]; t[0] = 1; t[1] = 2; t[2] = 5; t[3] = 4; ']
STT=['int s = 0; if (c->b28) { if (c->w0 == 4) s = 3; else if (c->w0 == 5) s = 2; else if (c->w0 == 2) s = 1; else s = 0; } ','int s; if (!c->b28) s = 0; else if (c->w0 == 4) s = 3; else if (c->w0 == 5) s = 2; else s = c->w0 == 2; ','int s = 0; if (c->b28) { switch (c->w0) { case 4: s = 3; break; case 5: s = 2; break; case 2: s = 1; break; } } ','int s = 0; if (c->b28) { if (c->w0 == 4) s = 3; else if (c->w0 == 5) s = 2; else if (c->w0 == 2) s = 1; } ']
H='''static inline u8 fr(Di& d, u8* t, int s) { for (int i = s; i <= 3; i++) for (int j = 0; j < d.n; j++) if (d.m[j].res == t[i]) return t[i]; return 1; }
static inline u8 fa(Di& d) { for (int j = 0; j < d.n; j++) if (d.m[j].asp == 2) return 2; for (int j = 0; j < d.n; j++) if (d.m[j].asp == 1) return 1; return 0; }
'''
FND=[(H,'u8 r = fr(d, (u8*)t, s); u8 a = fa(d); '),
 ('','u8 r = 1; for (int i = s; i <= 3; i++) { for (int j = 0; j < d.n; j++) if (d.m[j].res == t[i]) { r = t[i]; goto ok; } } ok: u8 a = 0; for (int j = 0; j < d.n; j++) if (d.m[j].asp == 2) { a = 2; goto ok2; } for (int j = 0; j < d.n; j++) if (d.m[j].asp == 1) { a = 1; break; } ok2: ')]
END='Rs rs; fn_0105ae08(r, &rs); Cf cf; memset(&cf, 0, 16); cf.res = r; cf.fmt = 0; cf.asp = a; cf.pitch = rs.w * 4; if (fn_0105ada8(0, &cf, 0, 1) < 0) { FL} c->w = rs.w; c->h = rs.h; St st; '.replace('FL',FLE)
SL=['while (fn_0105ade8(0, 0, &st) != 0 || st.state != 0) sc1(300, 141); ','for (;;) { if (fn_0105ade8(0, 0, &st) == 0 && st.state == 0) break; sc1(300, 141); } ']
L='c->w4 = st.dm.asp; c->w8 = st.dm.scan; return 0; '
if __name__!='x':
 for t in TAB:
  for s_ in STT:
   for h,f_ in FND:
    for sl in SL[:1]:
     C('00b7c0f4','P1C',z+h+'int f(C* c) { Di d; %sfn_0105adc8(0, 0, &d); %s%s%s%s%s}'%(t,s_,f_,END,sl,L))
     C('00b7c0f4','P1C',z+h+'int f(C* c) { Di d; fn_0105adc8(0, 0, &d); %s%s%s%s%s%s}'%(t,s_,f_,END,sl,L))
if __name__=='__main__': r=par('00b7c0f4',F['00b7c0f4'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
