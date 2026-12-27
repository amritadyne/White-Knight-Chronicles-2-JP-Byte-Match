exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
LG='extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }\n'
FC='"d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c"'; FD='"d:/prj/sgx/newsgsys/source/sgsfile/filedev.c"'
L=lambda f,n,s,a:'if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], %s, %d, "%s", g_014324b0_[0]%s);'%(f,n,s,a)
O=[]
h=LG+'struct Ct { int m_0, m_4, m_8, m_12; }; struct Gc { int m_0; Ct* m_4; int m_8; int m_12; }; extern "C" { extern Gc g_0153abd0_; }\n'
l=L(FC,165,"'%s%s' unknown context ID (%d)\\n",', n, k')
for a in ('if (k >= 0 && k <= g_0153abd0_.m_8 - 1) return &g_0153abd0_.m_4[k]; if (n) { %s } return 0;'%l,'Ct* r = 0; if (k >= 0 && k <= g_0153abd0_.m_8 - 1) r = &g_0153abd0_.m_4[k]; else if (n) { %s } return r;'%l,'if (k < 0 || k > g_0153abd0_.m_8 - 1) { if (n) { %s } return 0; } return &g_0153abd0_.m_4[k];'%l):
 O.append((h,a))
A('00aa97c4','int k, const char* n','iPKc',O,'Ct*',900)
O=[]
l=L(FC,269,"'%sPopContext' context stack underflow\\n",'')
for st in (stub('int','stub_00aacba8',''),'extern "C" int fn_00aacba8();\n'):
 fn='stub_00aacba8()' if 'static' in st else 'fn_00aacba8()'
 for a in ('Ct* e = fd(%s);'%fn,'int k = %s; Ct* e = fd(k);'%fn):
  for fd in ('for (int i = 0; i < g_0153abd0_.m_8; i++) { Ct* e = &g_0153abd0_.m_4[i]; if (e->m_0 == k) return e; } return &g_0153abd0_.m_4[g_0153abd0_.m_12];','for (int i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].m_0 == k) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12];'):
   for z in ('if (e->m_12 > 0) { e->m_12--; return 1; } %s return 0;'%l,'if (e->m_12 <= 0) { %s return 0; } e->m_12--; return 1;'%l):
    O.append((h+st+'static inline Ct* fd(int k) { %s }\n'%fd,a+z))
A('00aa9c3c','','v',O,'int',900)
O=[]
for st in (stub('int*','stub_00aabb8c','int, const char*')+stub('int','stub_00ab0f9c','int, const char*'),'extern "C" { int* fn_00aabb8c(int, const char*); int fn_00ab0f9c(int, const char*); }\n'):
 x='stub' if 'static' in st else 'fn'
 for g in ('g_0135498c_[0]','g_0135498c_'):
  hh='extern "C" { extern const char* g_0135498c_%s; }\n'%('[]' if '[' in g else '')+st
  O.append((hh,'const char* n = %s; int* p = %s_00aabb8c(a, n); if (p && %s_00ab0f9c(b, n) >= 0) p[1] = b;'%(g,x,x)))
  O.append((hh,'int* p = %s_00aabb8c(a, %s); if (p && %s_00ab0f9c(b, %s) >= 0) p[1] = b;'%(x,g,x,g)))
  O.append((hh,'const char* n = %s; int* p = %s_00aabb8c(a, n); if (!p) return; if (%s_00ab0f9c(b, n) < 0) return; p[1] = b;'%(g,x,x)))
A('00aabe78','int a, int b','ii',O,'void',900)
O=[]
hh=LG+'struct Dv { int m_0, m_4; char z[592]; }; struct Gd { int z[2]; Dv m_8[16]; u8 m_9608[16]; }; extern "C" { extern Gd g_0153abe0_; void* fn_00bc8580(void*, const void*, u32); }\n'+stub('int','stub_00aabb8c','int, const char*')+stub('int','stub_00ab0f9c','int, const char*')
l1=L(FD,120,"'%sAddDevice' invalid arguments (%X)\\n",', d'); l2=L(FD,126,"'%sAddDevice' already exist device (%d)\\n",', d->m_0')
for a in ('if (!d || (u32)d->m_0 > 15) { %s return 0; } Q'%l1,):
 for q in ('if (stub_00aabb8c(d->m_0, 0)) { %s return 0; } if (stub_00ab0f9c(d->m_4, "AddDevice") < 0) return 0; C g_0153abe0_.m_9608[d->m_0] = 0; return 1;'%l2,'int e = stub_00aabb8c(d->m_0, 0); if (e) { %s return 0; } if (stub_00ab0f9c(d->m_4, "AddDevice") < 0) return 0; C g_0153abe0_.m_9608[d->m_0] = e; return 1;'%l2):
  for c in ('g_0153abe0_.m_8[d->m_0] = *d;','fn_00bc8580(&g_0153abe0_.m_8[d->m_0], d, 600);'):
   O.append((hh,a.replace('Q',q.replace('C g',c+' g'))))
A('00aac308','const Dv* d','PK2Dv',O,'int',900)
O=[]
hh='extern "C" { extern const u16* g_01435078_[]; int fn_00bcb570(const char*, char**, int); int fn_00aa809c(char**, const char*, int); extern const char g_01205590_[]; }\n'+stub('u32','stub_00aa82f4','const char*, char*, int, const char*')
IS='static inline int isd(int c) { return g_01435078_[0][c] & 32; }\nstatic inline int num(const char* b) { for (; *b; b++) { int c = *b; if (!isd(c) && c != 45 && c != 43 && c != 46) return 0; } return 1; }\n'
for lp in ('for (const char* q = b; *q; q++) { int c = *q; if (!(g_01435078_[0][c] & 32) && c != 45 && c != 43 && c != 46) { if (o) *o = fn_00aa809c(t, b, d); return r; } } if (o) *o = fn_00bcb570(b, 0, 10); return r;','if (num(b)) { if (o) *o = fn_00bcb570(b, 0, 10); } else { if (o) *o = fn_00aa809c(t, b, d); } return r;','int v; if (num(b)) { if (o) *o = fn_00bcb570(b, 0, 10); return r; } if (o) *o = fn_00aa809c(t, b, d); return r;'):
 for a in ('char b[32]; u32 r = stub_00aa82f4(s, b, 32, g_01205590_); if (!b[0]) { if (o) *o = d; return r; } ','char b[32]; u32 r = stub_00aa82f4(s, b, 32, g_01205590_); if (b[0] == 0) { if (o) *o = d; } else '):
  if a.endswith('else '): lp2='{ '+lp.replace('return r;','goto e;')+' } e: return r;'
  else: lp2=lp
  O.append((hh+IS,a+lp2))
A('00aa85ec','const char* s, int* o, char** t, int d','PKcPiPPci',O,'u32',900)
