exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='''struct Js { char z[8]; struct Jb* m_8; char z1[16]; }; struct Jb; struct Jq; struct Gv { int m_0; volatile int m_4; char z0[32]; int m_40; char z1[56]; Jb* m_100; char z2[12]; void* m_116; int m_120; char z3[4]; int m_128; int m_132[31]; Js* m_256; volatile int m_260; char z4[8432]; volatile int m_8696; char z5[20]; char m_8720[16]; }; extern "C" { extern Gv g_01534ce0_; void fn_00a935d8(%s); void fn_00a92690(Jb*, int); void fn_00a92a44(); void fn_00a90160(Jq*); int fn_00a92aec(Jq*); Jb* fn_00a931a4(Jb*); extern char g_01431434_[]; void fn_00a92424(Jq*, void*, void*, int, int, int, void*); void fn_00a92520(); void fn_00a91634(); void fn_00bc8580(void*, const void*, u32); void fn_00a92270(Jq*, int, const void*, int); void fn_00a90180(Jq*); }
'''
O=[]
for ty in ('float','double'):
 for w in ('while (g_01534ce0_.m_4 >= 0 && g_01534ce0_.m_4 <= 5) fn_00a935d8(0.001f);',):
  for v in (0,1):
   h=H%ty
   if v: h=h.replace('volatile int m_260','int m_260')
   for r in ('if (!fn_00a92aec(b)) return 0; %s return 1;','if (fn_00a92aec(b)) { %s return 1; } return 0;','if (fn_00a92aec(b) == 0) return false; %s return true;'):
    O.append((h,'g_01534ce0_.m_8696 = 1; '+w+' fn_00a92690(g_01534ce0_.m_100, 0); for (int i = 0; i < g_01534ce0_.m_260; i++) fn_00a92690(g_01534ce0_.m_256[i].m_8, 0); fn_00a92a44(); fn_00a90160(a); '+r%'fn_00a931a4(g_01534ce0_.m_100); for (int i = 0; i < g_01534ce0_.m_260; i++) fn_00a931a4(g_01534ce0_.m_256[i].m_8); g_01534ce0_.m_8696 = 0;'))
H1=(H%'float')+stub('void','stub_00a888d4','Jq*, int, int, int')+stub('void','stub_00a88a7c','Jq*, int, int')
H2=H1.replace('Js* m_256','int m_252; Js* m_256').replace('m_132[31]','m_132[30]') if 0 else H1
O=[]
for cp in ('Rg t; t = *(Rg*)g_01534ce0_.m_132;','Rg t; fn_00bc8580(&t, g_01534ce0_.m_132, 124);','Rg t; Rg* tp = &t; fn_00bc8580(tp, g_01534ce0_.m_132, 124);','int t[32]; fn_00bc8580(t, g_01534ce0_.m_132, 124);','int t[32]; __builtin_memcpy(t, g_01534ce0_.m_132, 124);'):
 for lp in ('for (int i = 0; i <= 30; i++) if (k & (1 << i)) stub_00a888d4(q, 8706, i, t[i]);','for (int i = 0; i < 31; i++) if ((k >> i) & 1) stub_00a888d4(q, 8706, i, t[i]);',):
  for cs in ('struct { int a; int b, c, d, e; } c = { 0x11000001, x, y, 4096, 4096 };','int c[5]; c[0] = 0x11000001; c[1] = x; c[2] = y; c[4] = 4096; c[3] = 4096;','struct { u32 a; int b, c, d, e; } c; c.a = 0x11000001; c.b = x; c.c = y; c.d = 4096; c.e = 4096;','struct { u32 a; int b, c, d, e; } c; c.a = 0x11000001; c.b = x; c.c = y; c.e = 4096; c.d = 4096;'):
   for kk in ('int k = g_01534ce0_.m_128; g_01534ce0_.m_128 = 0;','int& k = n; k = g_01534ce0_.m_128; g_01534ce0_.m_128 = 0;'):
    for rg in ('struct Rg { union { u32 u; int i; float f; } v[31]; };\n','struct Rg { union { u32 u; int i; float f; } v[31]; } __attribute__((aligned(16)));\n','struct Rg { int v[31]; } __attribute__((aligned(16)));\n'): O.append((rg+H2,'fn_00a92424(q, g_01431434_, g_01534ce0_.m_116, 0, 0, g_01534ce0_.m_120, g_01534ce0_.m_8720); if (r) stub_00a88a7c(q, 514, g_01534ce0_.m_40); if (n >= 0) stub_00a888d4(q, 8706, 4, n); fn_00a92520(); %s if (k) { %s fn_00a91634(); %s } else fn_00a91634(); %s fn_00a92270(q, 8960, (void*)&c, 5); fn_00a90180(q);'%(kk,cp,lp,cs)))
O=[(h,b if 'Rg t' not in b else b.replace(', t[i])',', t.v[i])' if '{ int v' in h else ', t.v[i].i)')) for h,b in O]
O+=[(h,b.replace('t.v[i]','(*tp).v[i]')) for h,b in O if 'tp' in b]
G('00a89014','Jq* q, int z0, int n, int x, int y, int r','P2Jqiiiii',O,w=2600)
sc,D=bat.score('00a89014',['#include "wkc2.h"\n'+h+'void f(Jq* q, int z0, int n, int x, int y, int r) { %s }\n// as ._Z1fP2Jqiiiii 00a89014\n'%b for h,b in O]); print(sc)
