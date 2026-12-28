from hv1 import *; from cds import cds; import itertools
w=sys.argv[1]; s=lambda a:open(S+'/hp/v_%s.cpp'%a).read()
if w=='a':
  t=s('00d8e31c').replace('struct Ar {','struct As {').replace('Ar(T* p, int s, int k)','As(T* p, int s, int k)').replace('Ar<void>','As<char>').replace('void* v, int n, void* p','char* v, int n, char* p')
  t=t[:t.index('// as')]+'// as ._ZN2R3C1EPciS0_iRK2Aaf 00d8e31c\n'
  V='m_32.q = vec_sub(a.mx.q, a.mn.q); m_32.q = vec_madd(m_32.q, sp(0.5f), ZERO()); m_48.q = vec_add(a.mn.q, a.mx.q); m_48.q = vec_madd(m_48.q, sp(0.5f), ZERO());'
  r=cds('00d8e31c',t,[('v',V,[V.replace('a.mn.q, a.mx.q','a.mx.q, a.mn.q'),'hkV& h = m_32; h.q = vec_sub(a.mx.q, a.mn.q); h.q = vec_madd(h.q, sp(0.5f), ZERO()); hkV& c = m_48; c.q = vec_add(a.mn.q, a.mx.q); c.q = vec_madd(c.q, sp(0.5f), ZERO());']),('n','m_64(v, (n + 3) / 4, (n + 3) / 4)',['m_64(v, (n + 3 & ~3) / 4, (n + 3 & ~3) / 4)']),('i','m_76(n), ',['']),('sp','static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }',['struct Sp { union { float f[4]; V4 q; }; Sp(float x) { f[0] = x; } }; static inline V4 sp(const Sp& s) { return vec_splat(s.q, 0); }'])],secs=60,out='hp/kg1a')
if w=='b':
  t=s('00f7f010').replace('u32 i = ix / st;','const u32 i0 = ix / st; u32 i = i0;')
  r=cds('00f7f010',t,[('s','void set(u32 a, int s) { p = a & ~15; off = a & 15; n = (s + off + 15) & ~15; }',['void set(u32 a, int s) { p = a & ~15; off = a & 15; n = (off + 15 + s) & ~15; }','void set(u32 a, int s) { p = a & ~15; off = a & 15; n = (s + (off + 15)) & ~15; }']),
   ('o','o[2].set(k->m_104 + k->m_64 + i * k->m_96, i == last ? k->m_100 : k->m_96);',['const int sz = i == last ? k->m_100 : k->m_96; o[2].set(k->m_104 + k->m_64 + i * k->m_96, sz);','{ Dm& d = o[2]; const u32 a = k->m_104 + k->m_64 + i * k->m_96; d.p = a & ~15; d.off = a & 15; const int sz = i == last ? k->m_100 : k->m_96; d.n = (sz + d.off + 15) & ~15; }']),
   ('q','{ i = i % t; o[3].set(k->m_104 + k->m_64 + i * k->m_96, i == last ? k->m_100 : k->m_96); }',['{ i = i % t; Dm& d = o[3]; const u32 a = k->m_104 + k->m_64 + i * k->m_96; d.p = a & ~15; d.off = a & 15; const int sz = i == last ? k->m_100 : k->m_96; d.n = (sz + d.off + 15) & ~15; }']),
   ('1','o[1].p = k->m_104; o[1].off = k->m_104 & 15; o[1].n = (k->m_64 + 15) & ~15;',['{ Dm& d = o[1]; d.p = k->m_104; d.off = k->m_104 & 15; d.n = (k->m_64 + 15) & ~15; }']),('n','if (n == 4) {',['if (n != 4) return; {'])],secs=60,out='hp/kg1b')
if w=='c':
  A=s('00df2d68'); A=A[:A.index('struct Ob;')]
  t=A+'''struct Wd { char p[805]; u8 m_805, m_806, m_807; }; struct Gd { char p[36]; u32 a : 20, fl : 2, b : 10; }; struct Dc { char p[8]; u8 m_8, m_9; u16 m_10, m_12; }; struct Ob { char p[8]; Wd* m_8; char q[188]; Gd* m_200; char r[20]; Dc m_224; void f(); }; extern "C" void stub_act(Wd*, Gd*) asm(".fn_00E420B8");
struct Dw { u8 m_0, m_1; };
void Ob::f() { Gd* g = m_200; if (g && g->fl) return; if (m_224.m_8 == 5) return; if (!m_8) return; Dc& d = m_224; m_224.m_12 = 0; m_224.m_10 = 0; stub_act(m_8, g); const Dw& e = *(Dw*)&m_8->m_805; const int w = m_8->m_807, m = d.m_9; int a = e.m_0; if ((w & 3) < (m & 3)) a = ~a; int b = e.m_1; if (w < m) b = ~b; d.m_10 = (d.m_10 & 0x3fff) | (a << 14); d.m_12 = (d.m_12 & 0x3fff) | (b << 14); }
// as ._ZN2Ob1fEv 00df2d68
'''
  r=cds('00df2d68',t,[('a','int a = e.m_0; if ((w & 3) < (m & 3)) a = ~a; int b = e.m_1; if (w < m) b = ~b;',['int a = (w & 3) < (m & 3) ? ~e.m_0 : e.m_0; int b = w < m ? ~e.m_1 : e.m_1;','u16 a = (w & 3) < (m & 3) ? ~e.m_0 : e.m_0; u16 b = w < m ? ~e.m_1 : e.m_1;','int a = (w & 3) >= (m & 3) ? e.m_0 : ~e.m_0; int b = w >= m ? e.m_1 : ~e.m_1;','int a = e.m_0; if (unsigned(w & 3) < unsigned(m & 3)) a = ~a; int b = e.m_1; if (w < m) b = ~b;']),
   ('s','d.m_10 = (d.m_10 & 0x3fff) | (a << 14); d.m_12 = (d.m_12 & 0x3fff) | (b << 14);',['struct Bf { u16 h : 2, l : 14; }; ((Bf*)&d.m_10)->h = a; ((Bf*)&d.m_12)->h = b;','const u16 a1 = a << 14, b1 = b << 14; d.m_10 = (d.m_10 & 0x3fff) | a1; d.m_12 = (d.m_12 & 0x3fff) | b1;']),
   ('w','const int w = m_8->m_807, m = d.m_9;',['const int m = d.m_9, w = m_8->m_807;','const u8 w = m_8->m_807, m = d.m_9;'])],secs=60,out='hp/kg1c')
raw(r,n=0,m=60)
