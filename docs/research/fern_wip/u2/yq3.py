exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct Vb { int m_0; u32 m_4; u32 m_8; u16 m_12, m_14, m_16, m_18, m_20; char m_24[4]; }; extern "C" void* fn_00bc80a0(void*, int, u32);\n'
O=[]
for tr in ('if (n > 8) __builtin_trap();','if (n > 8) __asm__ volatile ("trap");','if (!(n <= 8)) __asm__ volatile ("tw 31,1,1");'):
 for sw in ('switch (k) { case 1: p->m_12 = 12; p->m_14 = 1; break; case 3: p->m_12 = 20; p->m_14 = 2; p->m_16 = 0; p->m_18 = 12; break; case 7: p->m_12 = 36; p->m_14 = 3; p->m_16 = 0; p->m_18 = 12; p->m_20 = 20; break; }','if (k == 1) { p->m_12 = 12; p->m_14 = 1; } else if (k == 3) { p->m_12 = 20; p->m_14 = 2; p->m_16 = 0; p->m_18 = 12; } else if (k == 7) { p->m_12 = 36; p->m_14 = 3; p->m_16 = 0; p->m_18 = 12; p->m_20 = 20; }','if (k == 3) { p->m_12 = 20; p->m_14 = 2; p->m_16 = 0; p->m_18 = 12; } else if (k == 7) { p->m_12 = 36; p->m_14 = 3; p->m_16 = 0; p->m_18 = 12; p->m_20 = 20; } else if (k == 1) { p->m_12 = 12; p->m_14 = 1; }'):
  O.append((h,tr+' p->m_0 = k; p->m_4 = f; p->m_8 = n; p->m_12 = 0; p->m_16 = 0; p->m_18 = 0; p->m_20 = 0; %s fn_00bc80a0(p->m_24, 0, p->m_12 * p->m_8);'%sw))
A('00aff8e4','Vb* p, int k, u32 n, u32 f','P2Vbijj',O,'void',900)
A('00b007cc','Vb* p, int k, u32 n, u32 f','P2Vbijj',O,'void',200)
O=[]
h='struct Im { u8 m_0; char z[7]; u16 m_8, m_10; int y; void* m_16; }; struct Tx { u8 m_0, m_1, m_2, m_3, m_4, m_5, m_6, m_7; u32 m_8; int m_12, m_16, m_20; void* m_24; int m_28, m_32, m_36; u8 m_40, m_41; int m_44, m_48; u16 m_52, m_54, m_56, m_58; };\n'
for st in (stub('int','stub_00b7798c','int'),stub('u8','stub_00b7798c','u8'),'extern "C" int fn_00b7798c(int);\n','extern "C" u8 fn_00b7798c(u8);\n'):
 fn='stub_00b7798c' if 'static' in st else 'fn_00b7798c'
 for m0 in ('t->m_0 = (i->m_0 & 32) == 0 ? 2 : 1;','t->m_0 = !(i->m_0 & 32) + 1;','t->m_0 = (i->m_0 & 32) ? 1 : 2;'):
  O.append((h+st,'t->m_1 = 0; t->m_2 = %s(i->m_0 & 0x9f); t->m_3 = 1; %s t->m_4 = 0; t->m_8 = o; t->m_24 = i->m_16; t->m_5 = 0; t->m_40 = 2; t->m_6 = 0; t->m_7 = 0; t->m_41 = 0; t->m_52 = i->m_8; t->m_54 = i->m_10; t->m_58 = 0; t->m_48 = 64; t->m_12 = 0; t->m_28 = 64; t->m_16 = 0; t->m_32 = 64; t->m_20 = 0; t->m_36 = 64; t->m_44 = 0; t->m_56 = 0;'%(fn,m0)))
A('00affbfc','Tx* t, const Im* i, u32 o','P2TxPK2Imj',O,'void',900)
O=[]
h='struct Sg { u16 a, b; }; struct Ts { char z[16]; Sg m_16[26]; };\n'
h='struct Ts { char z[16]; struct { u16 a, b; } e[1]; char y[102]; u16 m_122; char x[8]; int m_132; }; extern "C" { extern u16 g_0141c66a_; }\nstatic inline u8 fl(int m) { switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0; }\nstatic inline u32 fl2(int m) { switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0; }\nstatic inline u8 fl3(int m) { if (m == 0x8007) return 1; if (m == 0x8008) return 2; if (m == 0x800a) return 3; if (m == 0x800b) return 4; return 0; }\n'
print('todo b0055c')
