exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
LG='extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }\n'
FS='"d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c"'
L=lambda n,s,a:'if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], %s, %d, "%s"%s);'%(FS,n,s,a)
O=[]
h='struct Pp { char z[16]; s64 m_16, m_24; int m_32, m_36, m_40; }; struct Fh { char z[560]; s64 m_560; char y[40]; u32 m_608; int m_612, m_616, m_620, m_624, m_628; }; extern "C" { Pp* fn_00ab166c(Fh*, s64); s64 fn_00ab15f8(Fh*, s64); }\n'+stub('s64','stub_00ab1598','Fh*')
for ty in ('s64','int'):
 for a in ('if (n > lim) n = lim;','n = n > lim ? lim : n;','int k = n > lim ? lim : n;'):
  k='k' if 'int k' in a else 'n'
  O.append((h,'if (p->m_616 > 0) return; int n = stub_00ab1598(p) - p->m_560; Pp* e = fn_00ab166c(p, n); if (e) { %s lim = fn_00ab15f8(p, e->m_16) - p->m_560; p->m_608 = d + p->m_560; %s p->m_612 = p->m_616 = K; p->m_620 = p->m_624 = p->m_628 = 0; p->m_560 = fn_00ab15f8(p, e->m_24); e->m_40++; } else { p->m_608 = d + p->m_560; p->m_612 = p->m_616 = n; p->m_620 = p->m_624 = p->m_628 = 0; p->m_560 += n; }'.replace('K',k).replace('int n =','%s n ='%ty)%('s64',a)))
A('00ab1768','Fh* p, u32 d','P2Fhj',O,'void',900)
O=[]
h='struct Rq { u8 z0[12]; int m_12; char* m_16; char* m_20; s64 w[2]; }; '
h='struct Rq { s64 m_0; int m_8, m_12; char* m_16; char* m_20; s64 m_24, m_32; u8 m_36, m_37; }; extern "C" { int fn_00ab0ecc(int, int, int, int, Rq*); int fn_00ab1c5c(const void*, char*); }\n'+stub('int','stub_00ab18e4','const char*, int*, int*, char*')+stub('void','stub_00ab1d34','const char*, int')
T='''int d0, d1; char p1[512]; char p0[512]; char st[600]; p0[0] = 0; p1[0] = 0; int r = stub_00ab18e4(a, &d1, &d0, p0); if (r < 0) return r; r = stub_00ab18e4(b, &d1, &d0, p1); if (r < 0) return r; if (fn_00ab1c5c(a, st) == -2) return -2; if (fn_00ab1c5c(b, st) >= 0) { if (!(m & 1)) return -201; stub_00ab1d34(b, 1); } Rq q; __builtin_memset(&q, 0, 40); q.m_36 = 1; q.m_12 = m; q.m_16 = p0; q.m_20 = p1; q.m_37 = 0; return fn_00ab0ecc(d0, d1, 1, 12, &q);'''
O.append((h,T)); O.append((h,T.replace('int d0, d1;','int d1, d0;'))); O.append((h,T.replace('char p1[512]; char p0[512];','char p0[512]; char p1[512];')))
O.append((h.replace('s64 m_24, m_32; u8 m_36','s64 m_24; int m_32; u8 m_36'),T))
A('00ab1e44','const char* a, const char* b, int m','PKcS0_i',O,'int',900)
O=[]
h=LG+'struct V4 { s64 a[4]; }; struct Nd { Nd* m_0; int y; V4 m_8; int m_40; }; struct Pp { char z[664]; Nd* m_664; int m_668; }; struct Gg { int z[6]; int m_24; Nd* m_28; }; extern "C" extern Gg g_0153d1d0_;\n'+stub('void','stub_00aac798','')+stub('void','stub_00aac86c','')
l=L(845,"empty branch slot (%d)\\n",', n')
for f in ('while (p->m_664) { Nd* e = p->m_664; g_0153d1d0_.m_24++; p->m_664 = e->m_0; e->m_0 = g_0153d1d0_.m_28; g_0153d1d0_.m_28 = e; } p->m_668 = 0;',):
 for g in ('for (int i = n - 1; i >= 0; i--) { Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_24--; g_0153d1d0_.m_28 = e->m_0; e->m_8 = v[i]; e->m_0 = p->m_664; e->m_40 = 0; p->m_664 = e; }','for (int i = 0; i < n; i++) { Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_24--; g_0153d1d0_.m_28 = e->m_0; e->m_8 = v[n - 1 - i]; e->m_40 = 0; e->m_0 = p->m_664; p->m_664 = e; }','for (int i = 0; i < n; i++) { Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_24--; g_0153d1d0_.m_28 = e->m_0; e->m_8 = v[n - i - 1]; e->m_0 = p->m_664; e->m_40 = 0; p->m_664 = e; }'):
  O.append((h,'stub_00aac798(); '+f+' if (g_0153d1d0_.m_24 <= n) { stub_00aac86c(); %s return 0; } %s stub_00aac86c(); return 1;'%(l,g)))
  O.append((h,'stub_00aac798(); '+f+' if (g_0153d1d0_.m_24 > n) { %s stub_00aac86c(); return 1; } stub_00aac86c(); %s return 0;'%(g,l)))
A('00ab2160','Pp* p, const V4* v, int n','P2PpPK2V4i',O,'int',900)
O=[]
h=LG+'struct Fh { int m_0; u8 m_4, m_5, m_6, m_7, m_8; char z[623]; int m_632; char y[36]; int m_672, m_676; }; struct Gg { int m_0; Fh* m_4; int m_8; }; extern "C" { extern Gg g_0153d1d0_; void fn_00ab0ad0(Fh*); void fn_00ab2bcc(Fh*, int); }\n'+stub('void','stub_00ab2900','Fh*')+stub('void','stub_00ab22f0','Fh*, int, int, void*, int, int')
l=L(237,"'%s%s' unknown file handle ID (%d)\\n",', g_014324b0_[0], "Close", k')
h1=h.replace('struct Gg','struct Gg').rstrip()+'\n'
B='p->m_7 = 1; fn_00ab0ad0(p); if (p->m_632 == 0) { p->m_8 = 1; p->m_676 = 0; p->m_672 = 0; stub_00ab22f0(p, 1, 5, 0, 0, 0); } else { stub_00ab22f0(p, 1, 5, 0, 0, 0); fn_00ab2bcc(p, 1); stub_00ab2900(p); }'
gt='static inline Fh* gt(int k) { if (k >= 0 && k <= g_0153d1d0_.m_8 - 1) { Fh* p = &g_0153d1d0_.m_4[k]; if (p->m_4 && p->m_7 != 1) return p; } %s return 0; }\n'%l
O+=[(h+gt,'Fh* p = gt(k); if (!p) return; '+B),(h+gt,'Fh* p = gt(k); if (p) { %s }'%B),(h,'Fh* p; if (k < 0 || k > g_0153d1d0_.m_8 - 1 || !(p = &g_0153d1d0_.m_4[k])->m_4 || p->m_7 == 1) { %s return; } %s'%(l,B))]
A('00ab2c48','int k','i',O,'void',900)
