exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Im { u8 m_0; char z[7]; u16 m_8, m_10; int y; void* m_16; }; struct Tx { u8 m_0, m_1, m_2, m_3, m_4, m_5, m_6, m_7; u32 m_8; int m_12[3]; void* m_24; int m_28[3]; u8 m_40, m_41; int m_44, m_48; u16 m_52, m_54, m_56, m_58; };\nstatic __attribute__((noinline)) u8 x_(int a) { __asm__ volatile("" : : "r"(a) : "memory"); return a; }\nextern "C" u8 fn_00b7798c(int);\n'
T='t->m_0 = (i->m_0 & 32) ? 1 : 2;'
L1='for (int j = 0; j < 3; j++) { t->m_12[j] = 0; t->m_28[j] = 64; }'
L2='t->m_12[0] = 0; t->m_28[0] = 64; t->m_12[1] = 0; t->m_28[1] = 64; t->m_12[2] = 0; t->m_28[2] = 64;'
for L in (L1,L2):
 for a in ('t->m_1 = 0; u8 r = fn_00b7798c(i->m_0 & 0x9f); t->m_3 = 1; T t->m_2 = r; t->m_4 = 0; t->m_8 = o; t->m_24 = i->m_16; t->m_5 = 0; t->m_40 = 2; t->m_6 = 0; t->m_7 = 0; t->m_41 = 0;','t->m_1 = 0; t->m_2 = fn_00b7798c(i->m_0 & 0x9f); t->m_3 = 1; T t->m_4 = 0; t->m_8 = o; t->m_24 = i->m_16; t->m_5 = 0; t->m_40 = 2; t->m_6 = 0; t->m_7 = 0; t->m_41 = 0;','t->m_1 = 0; t->m_2 = fn_00b7798c(i->m_0 & 0x9f); T t->m_3 = 1; t->m_4 = 0; t->m_8 = o; t->m_5 = 0; t->m_24 = i->m_16; t->m_40 = 2; t->m_41 = 0; t->m_6 = 0; t->m_7 = 0;'):
  for e in ('t->m_52 = i->m_8; t->m_54 = i->m_10; t->m_58 = 0; t->m_48 = 64; LL t->m_44 = 0; t->m_56 = 0;','t->m_52 = i->m_8; t->m_54 = i->m_10; t->m_56 = 0; t->m_58 = 0; LL t->m_44 = 0; t->m_48 = 64;','t->m_52 = i->m_8; t->m_54 = i->m_10; t->m_58 = 0; t->m_44 = 0; t->m_48 = 64; LL t->m_56 = 0;'):
   O.append((h,(a+' '+e).replace(' T ',' '+T+' ').replace('LL',L)))
A('00affbfc','Tx* t, const Im* i, u32 o','P2TxPK2Imj',O,'void',900)
O=[]
F=['switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;','switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; default: return 0; }']
for rt in ('u8','int','u32'):
 for f in F:
  for w in ('u16* w = &p->m_122; u16 c = *w; if (c > 15) { int q = p->m_132++; p->e[q].a = 15; p->e[q].b = g_0141c66a_[30]; c = *w = q; }',):
   for bf in ('struct Fl { u32 r : 24; u32 a : 8; };','',):
     hh='struct Rg { u16 a, b; }; struct Ts { char z[12]; Rg r_; char y[106]; u16 m_122; char x[8]; int m_132; Rg* e() { return (Rg*)((char*)this + 12); } }; struct Gx { char z[30]; u16 m_30; }; extern "C" { extern Gx* g_0141c66a_; }\nstatic inline %s fl(int m) { %s }\n'%(rt,f)
     O.append((hh,'u8 a = fl(d); u8 b = fl(s); u32 i = p->m_122; if (i > 15) { int q = p->m_132++; Rg* g = (Rg*)((char*)p + 16 + q * 4 - 4); g[0].a = 0; Rg* w = (Rg*)((char*)p + (int)(q * 4 + 16)); *(u16*)((char*)w + 12) = 15; *(u16*)((char*)w + 14) = g_0141c66a_->m_30; p->m_122 = q; i = (u16)q; } *(u16*)((char*)p + *(u16*)((char*)p + (int)(i * 4 + 16) + 14)) = a | b << 8;'.replace('Rg* g = (Rg*)((char*)p + 16 + q * 4 - 4); g[0].a = 0; ','')))
A('00b0055c','Ts* p, int s, int d','P2Tsii',O,'void',1100)
