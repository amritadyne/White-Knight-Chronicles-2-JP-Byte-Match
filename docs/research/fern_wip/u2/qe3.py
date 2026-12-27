exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Tb { const char* m_0; u32 m_4, m_8; }; extern "C" { int fn_00bc97a0(const char*, const char*); }\nextern "C" { Tb g_01432794_[4] = { {"a", 1, 2} }; }\n'
for l in ('Tb* t = g_01432794_; for (; t->m_0; t++) if (fn_00bc97a0(t->m_0, n) == 0) break;','Tb* t = g_01432794_; while (t->m_0 && fn_00bc97a0(t->m_0, n) != 0) t++;'):
 for e in ('*b = t->m_8; *a = t->m_4;','u32 y = t->m_8; u32 x = t->m_4; *b = y; *a = x;','u32 x = t->m_4; *b = t->m_8; *a = x;'):
  O.append((h,l+' '+e))
A('00b5db50','const char* n, u32* a, u32* b','PKcPjS1_',O,'void',700)
O=[]
h='struct Pk { u32 m_0; u16 m_4, m_6; u32 m_8, m_12, m_16, m_20; int m_24, m_28; }; extern "C" { int fn_00bcdc70(const void*, const void*, u32); extern char g_011be3b8_[]; }\n'
c='if (((u32)p & 15) != 0) return -8; int r = fn_00bcdc70(p, g_011be3b8_, 4); if (r != 0) return -4; if (p->m_4 < 176) return -9; if (p->m_8 > n) return -7; p->m_24 = 0; p->m_28 = 0; if (p->m_12 != 1) return -9; return p->m_8;'
for rt in ('s64','long'):
 for x in (c,c.replace('p->m_24 = 0; p->m_28 = 0;','p->m_24 = r; p->m_28 = r;'),c.replace('if (((u32)p & 15) != 0)','if (__builtin_expect((u32)p & 15, 0))'),c.replace('((u32)p & 15)','(q & 15)').replace('if (','u32 q = (u32)p; if (',1),c.replace('((u32)p & 15)','(q & 15)').replace('bcdc70(p,','bcdc70((void*)q,').replace('if (','u32 q = (u32)p; if (',1),c.replace('if (((u32)p & 15) != 0) return -8; int r = fn_00bcdc70(p, g_011be3b8_, 4); if (r != 0) return -4;','if (((u32)p & 15) != 0) return -8; if (fn_00bcdc70(p, g_011be3b8_, 4) != 0) return -4;')):
  O.append((h+'static inline s64 g(Pk* p, u32 n) { %s }\n'%x,'return g(p, n);')); O.append((h,x))
  O.append((h,x.replace('return p->m_8;','return (s64)p->m_8;').replace('if (p->m_8 > n)','if (n < p->m_8)')))
A('00b60c94','Pk* p, u32 n','P2Pkj',O,'s64',900)
O=[]
h='struct Pj { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; };\nstatic inline u16 fi(Pj* p, u32* t, u32 k) { %s }\n'
c='u32* t = (u32*)((char*)p + p->m_64 + p->m_16);'
for g in ('int c = p->m_50; for (u16 j = 0; j != c; j++) if (t[j] == k) return j; return c;','for (u16 j = 0; j != p->m_50; j++) if (t[j] == k) return j; return p->m_50;','int c = p->m_50; for (u16 j = 0; j < c; j++) { if (t[j] == k) return j; } return c;','u16 c = p->m_50; for (u16 j = 0; j != c; j++) if (t[j] == k) return j; return c;','int r = p->m_50; for (u16 j = 0; j != p->m_50; j++) if (t[j] == k) { r = j; break; } return r;'):
 for sg in (0,1):
  hh=h%g
  if sg: hh=hh.replace('u32* t','int* t').replace('u32 k','int k')
  cc=c.replace('u32* t = (u32*)','int* t = (int*)') if sg else c
  for l in ('for (int i = 0; i != n; i++) o[i] = fi(p, t, a[i]);','int i = 0; if (n) do { o[i] = fi(p, t, a[i]); } while (++i != n);'): O.append((hh,cc+' '+l))
  O.append((hh,'if (n == 0) return; '+cc+' for (int i = 0; i != n; i++) *o++ = fi(p, t, *a++);'))
A('00b60d44','Pj* p, const u32* a, u16* o, int n','P2PjPKjPti',O,'void',900)
