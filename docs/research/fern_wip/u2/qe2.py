exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Tb { const char* m_0; u32 m_4, m_8; }; extern "C" { extern Tb g_01432794_[]; int fn_00bc97a0(const char*, const char*); }\n'
for b in ('Tb* t = g_01432794_; for (; t->m_0; t++) if (fn_00bc97a0(t->m_0, n) == 0) break; *a = t->m_4; *b = t->m_8;','Tb* t = g_01432794_; while (t->m_0 && fn_00bc97a0(t->m_0, n) != 0) t++; *a = t->m_4; *b = t->m_8;','Tb* t = g_01432794_; for (; t->m_0; t++) { if (!fn_00bc97a0(t->m_0, n)) break; } *a = t->m_4; *b = t->m_8;','int i = 0; for (; g_01432794_[i].m_0; i++) if (fn_00bc97a0(g_01432794_[i].m_0, n) == 0) break; *a = g_01432794_[i].m_4; *b = g_01432794_[i].m_8;'):
 for g in (h,h.replace('extern Tb g_01432794_[]','extern Tb* g_01432794_'),h.replace('extern Tb g_01432794_[];','').replace('extern "C"','extern "C" { Tb g_01432794_[4] = { {"a", 1, 2} }; }\nextern "C"')):
  O.append((g,b))
A('00b5db50','const char* n, u32* a, u32* b','PKcPjS1_',O,'void',700)
O=[]
h='struct Pk { u32 m_0; u16 m_4, m_6; u32 m_8, m_12, m_16, m_20; int m_24, m_28; }; extern "C" { int fn_00bcdc70(const void*, const void*, u32); extern char g_011be3b8_[]; }\n'
for c in ('if (((u32)p & 15) != 0) return -8; int r = fn_00bcdc70(p, g_011be3b8_, 4); if (r != 0) return -4; if (p->m_4 < 176) return -9; if (p->m_8 > n) return -7; p->m_24 = 0; p->m_28 = 0; if (p->m_12 != 1) return -9; return p->m_8;',):
 for x in (c,c.replace('p->m_24 = 0; p->m_28 = 0;','p->m_24 = r; p->m_28 = r;'),c.replace('p->m_24 = 0; p->m_28 = 0;','p->m_28 = 0; p->m_24 = 0;')):
  O.append((h,x)); O.append((h,x.replace('if (((u32)p & 15) != 0)','if (__builtin_expect((u32)p & 15, 0))')));O.append((h.replace('const void*, const void*, u32','u32, const void*, u32'),x.replace('((u32)p & 15) != 0','(p & 15) != 0').replace('bcdc70(p','bcdc70((u32)p')))
A('00b60c94','Pk* p, u32 n','P2Pkj',O,'int',700)
O=[]
h='struct Pj { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; };\n'
for c in ('u32* t = (u32*)((char*)p + p->m_64 + p->m_16);','char* q = (char*)p + p->m_64; u32* t = (u32*)(q + p->m_16);'):
 for l in ('for (int i = 0; i != n; i++) { u16 j; for (j = 0; j != p->m_50; j++) if (t[j] == a[i]) break; o[i] = j; }','for (int i = 0; i != n; i++) { u32 k = a[i]; u16 c = p->m_50; u16 j; for (j = 0; j != c; j++) if (t[j] == k) break; o[i] = j; }','for (int i = 0; i != n; i++) { int k = a[i]; u16 j; for (j = 0; j < p->m_50; j++) if (((int*)t)[j] == k) break; o[i] = j; }','for (int i = 0; i != n; i++) { int k = a[i]; int c = p->m_50; u16 j; for (j = 0; j != c; j++) if (((int*)t)[j] == k) break; o[i] = j; }','for (int i = 0; i != n; i++) { int k = a[i]; int c = p->m_50; int r = c; for (u16 j = 0; j != c; j++) if (((int*)t)[j] == k) { r = j; break; } o[i] = r; }'):
  O.append((h,'if (n == 0) return; '+c+' '+l)); O.append((h,c+' '+l))
A('00b60d44','Pj* p, const u32* a, u16* o, int n','P2PjPKjPti',O,'void',900)
