exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
LG='extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }\n'
FP='"d:/prj/sgx/newsgsys/source/sgsfile/fileps3.c"'
L=lambda n,s,a:'if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], %s, %d, "%s", %s);'%(FP,n,s,a)
RQ='struct Rq { int z; s64* m_4; s64* m_8; int y[2]; char* m_20; s64 m_24; int m_32; }; extern "C" { void fn_00aacdf8(const char*, Rq*); }\n'
for ad,nm in (('00aadf80','Disc close'),('00aafba8','Host close')):
 O=[]
 for vt in ('void','int'):
  h=LG+RQ+'extern "C" { int fn_01058a08(int); int fn_01058908(int); }\n'+stub(vt,'stub_00aac7c8','')
  a='if (g_0141c3d0_[0] & 8) fn_00aacdf8("%s", q); '%nm
  sy='stub_00aac7c8(); int r = fn_01058a08(k); if (r) { %s }'%L(1091,'failed to sync file (%X)\\n','r')
  cl='stub_00aac7c8(); int r = fn_01058908(k); if (r) { %s }'%L(1101,'failed to close file (%X)\\n','r')
  for md in ('if (*m == 2 || *m == 5 || *m == 7) { %s }'%sy,'switch (*m) { case 2: case 5: case 7: { %s } }'%sy,'int x = *m; if (x == 2 || x == 5 || x == 7) { %s }'%sy):
   O.append((h,a+'int k = *q->m_4; if (k >= 0) { %s %s } *q->m_4 = -1; *q->m_8 = 0; return 0;'%(md,'{ '+cl+' }')))
 A(ad,'int* m, int j, Rq* q','PiiP2Rq',O,'int',900)
for ad,nm,fn in (('00aae458','write','01058aa8'),('00aaf37c','read','01058948')):
 O=[]
 h=LG+RQ+'extern "C" { int fn_01058a48(int, s64, int, u64*); int fn_%s(int, void*, u64, u64*); void fn_00aad7d4(const char*, ...); }\n'%fn+stub('void','stub_00aac7c8','')
 for ab in ('__builtin_abs(r)','(r < 0 ? -r : r)'):
  IN='static inline int io(int k, s64 at, char* p, int n) { u64 a, b; stub_00aac7c8(); int r = fn_01058a48(k, at, 0, &a); if (r) return -%s; r = fn_%s(k, p, n, &b); if (r) return -%s; return b; }\n'%(ab,fn,ab)
  a='if (g_0141c3d0_[0] & 8) fn_00aacdf8("Host %s", q); char* p = q->m_20; '%nm
  e='if (g_0141c3d0_[0] & 8) fn_00aad7d4("Host %s err (%%X)\\n", c); return -1;'%nm
  O.append((h+IN,a.replace('char* p','int i = 0; char* p')+'while (i < q->m_32) { int c = io(*q->m_4, q->m_24 + i, p + i, q->m_32 - i); i += c; if (c < 0) { %s } } return q->m_32;'%e))
  O.append((h+IN,a+'for (int i = 0; i < q->m_32; ) { int c = io(*q->m_4, i + q->m_24, p + i, q->m_32 - i); i += c; if (c < 0) { %s } } return q->m_32;'%e))
  O.append((h+IN,a+'for (int i = 0; i < q->m_32; ) { int c = io(*q->m_4, i + q->m_24, p + i, q->m_32 - i); if (c < 0) { %s } i += c; } return q->m_32;'%e))
 A(ad,'int m, int j, Rq* q','iiP2Rq',O,'int',900)
O=[]
h=LG+'struct At { int a, b; char c[8]; }; struct Gg { int m_0; int y; u8 m_8[24]; u8 m_32[24]; s64 m_56; }; extern "C" { extern Gg g_0153d178_; int fn_0105afe8(void*, At*); void fn_00aae5d8(); }\n'
z='if (g_0153d178_.m_0) return 1; __builtin_memset(&g_0153d178_, 0, 64); g_0153d178_.m_0 = 1; '
for at in ('At t; t.a = 2; t.b = 32; t.c[0] = 0; ','At t = { 2, 32 }; '):
 O.append((h,z+'{ %s int r = fn_0105afe8(g_0153d178_.m_8, &t); if (r) { %s goto er; } } { %s int r = fn_0105afe8(g_0153d178_.m_32, &t); if (r) { %s goto er; } } return 1; er: fn_00aae5d8(); return 0;'%(at,L(79,'failed to create critical section (%X)\\n','r'),at,L(89,'failed to create suspend mutex (%X)\\n','r'))))
 O.append((h+'static inline int mk(void* m) { %s return fn_0105afe8(m, &t); }\n'%at,z+'int r = mk(g_0153d178_.m_8); if (r) { %s goto er; } r = mk(g_0153d178_.m_32); if (r) { %s goto er; } return 1; er: fn_00aae5d8(); return 0;'%(L(79,'failed to create critical section (%X)\\n','r'),L(89,'failed to create suspend mutex (%X)\\n','r'))))
A('00aae648','','v',O,'int',900)
O=[]
h='extern "C" { extern const char g_01205de8_[]; extern const char g_01205f58_[]; int fn_00ab51a4(const char*, const char*); u32 fn_00bc8710(const char*); }\n'+stub('void','stub_00ab515c','char*, const char*, int')+stub('void','stub_00ab53a8','char*, const char*, int')+'struct Pa { char z[28]; char m_28[256]; char m_284[256]; };\n'
for x in ('stub','fn'):
 hh=h if x=='stub' else h.split('static')[0]+'extern "C" { void fn_00ab515c(char*, const char*, int); void fn_00ab53a8(char*, const char*, int); }\nstruct Pa { char z[28]; char m_28[256]; char m_284[256]; };\n'
 O.append((hh,'X_00ab515c(d, g_01205de8_, n); if (fn_00ab51a4(s, p->m_28)) s += fn_00bc8710(p->m_28); X_00ab53a8(d, p->m_28, n); if (p->m_284[0]) { if (fn_00ab51a4(s, p->m_284)) s += fn_00bc8710(p->m_284); X_00ab53a8(d, p->m_284, n); } if (*s != 47) X_00ab53a8(d, g_01205f58_, n); X_00ab53a8(d, s, n);'.replace('X_',x+'_')))
A('00aad5d4','Pa* p, const char* s, char* d, int n','P2PaPKcPci',O,'void',900)
