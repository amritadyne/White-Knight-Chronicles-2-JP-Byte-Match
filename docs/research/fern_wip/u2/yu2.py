exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
LG='extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }\n'
FS='"d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c"'
L=lambda n,s,a:'if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], %s, %d, "%s"%s);'%(FS,n,s,a)
H=LG+'struct Fh { int m_0; u8 m_4, m_5, m_6, m_7, m_8, m_9, m_10, m_11; int m_12, m_16; char z[540]; s64 m_560; char y[44]; int m_612, m_616, m_620, m_624, m_628, m_632; char x[20]; s64 m_656; int m_664, m_668, m_672, m_676; }; struct Gg { int m_0; Fh* m_4; int m_8; }; extern "C" { extern Gg g_0153d1d0_; void fn_00ab404c(int, int); }\n'
CK='(k < 0 || k > g_0153d1d0_.m_8 - 1 || !(p = &g_0153d1d0_.m_4[k])->m_4 || p->m_7 == 1)'
gt=lambda nm:'static inline Fh* gt(int k) { if (k >= 0 && k <= g_0153d1d0_.m_8 - 1) { Fh* p = &g_0153d1d0_.m_4[k]; if (p->m_4 && p->m_7 != 1) return p; } %s return 0; }\n'%(L(237,"'%s%s' unknown file handle ID (%d)\\n",', g_014324b0_[0], "%s", k'%nm) if nm else '')
lg=lambda nm:L(237,"'%s%s' unknown file handle ID (%d)\\n",', g_014324b0_[0], "%s", k'%nm)
def two(h,nm,ret,body): return [(h+gt(nm),'Fh* p = gt(k); if (!p) return %s; %s'%(ret,body)),(h,'Fh* p; if %s { %s return %s; } %s'%(CK,lg(nm) if nm else '',ret,body))]
h=H+'extern "C" int fn_00ab3688(int);\n'+stub('void','stub_00aac798','')+stub('void','stub_00aac86c','')+stub('void','stub_00ab3540','int')
B='if (n >= fn_00ab3688(k)) n = fn_00ab3688(k); stub_00aac798(); p->m_628 = (n + p->m_628) % p->m_612; p->m_616 -= n; stub_00aac86c(); stub_00ab3540(k); return n;'
A('00ab3764','int k, int n','ii',two(h,'StrIncPtr','0',B)+two(h,'StrIncPtr','0',B.replace('if (n >= fn_00ab3688(k)) n = fn_00ab3688(k);','n = fn_00ab3688(k) > n ? n : fn_00ab3688(k);')),'int',800)
h=H+'extern "C" int fn_00ab15b0(Fh*);\n'
B='int r = 1; if (p->m_632 > 0) r = 3; if (p->m_5) r |= 4; if (p->m_616 > 0) r |= 8; if (p->m_6 && fn_00ab15b0(p) && !p->m_632 && (p->m_16 != 1 || p->m_616 <= 0)) r |= 16; if (p->m_9) r |= 32; if (p->m_10) r |= 64; return r;'
A('00ab3f0c','int k','i',two(h,'','0',B)+two(h,'','0',B.replace('int r = 1; if (p->m_632 > 0) r = 3;','int r = 1; if (p->m_632 > 0) r |= 2;').replace('r |= 16;','{ r |= 16; }')),'int',800)
O=[]
for rt in ('s64','int'):
 h=H+'extern "C" { int fn_00aab7ac(); int fn_00aab64c(); }\n'+stub(rt,'stub_00ab2484','Fh*, void*, int, int')
 B='m = (fn_00aab7ac() | m) & ~fn_00aab64c(); fn_00ab404c(k, 1); s64 r = stub_00ab2484(p, d, n, m); if (!(m & 0x10000)) { fn_00ab404c(p->m_0, 1); if (p->m_656 < 0) r = p->m_656; } return r;'
 O+=two(h,'ReadEx','-1',B)+two(h,'ReadEx','-1',B.replace('s64 r','int r'))
A('00ab48cc','int k, void* d, int n, int m','iPvii',O,'int',800)
h=H+stub('s64','stub_00ab1598','Fh*')
O=[]
for sw in ('if (w == 1) p->m_560 += o; else if (w == 2) p->m_560 = stub_00ab1598(p) - o; else if (w == 0) p->m_560 = o;','switch (w) { case 0: p->m_560 = o; break; case 1: p->m_560 += o; break; case 2: p->m_560 = stub_00ab1598(p) - o; break; }'):
 for mx in ('if (p->m_560 < 0) p->m_560 = 0;','p->m_560 = p->m_560 < 0 ? 0 : p->m_560;'):
  for mn in ('s64 e = stub_00ab1598(p); p->m_560 = p->m_560 > e ? e : p->m_560;','if (p->m_560 > stub_00ab1598(p)) p->m_560 = stub_00ab1598(p);'):
   O+=two(h,'SeekEx','-1','if (!(m & 0x10000)) fn_00ab404c(k, 1); %s %s if (p->m_12 & 32) { %s } return p->m_560;'%(sw,mx,mn))
A('00ab4bac','int k, s64 o, int w, int m','ixii',O,'s64',800)
O=[]
PU='if (d && n > 0) { *d++ = *s; n--; } s++;'
SK="while (*s == 92 || *s == 47) s++;"
for w in ("for (n--; *s; ) { if (*s == 92 || *s == 47) { if (d && n > 0) { *d++ = *s++; n--; } %s } else if (*s == 46 && s[1] == 47) { s += 2; %s } else if (*s == 46 && s[1] == 46 && s[2] == 47) { %s %s %s %s } else { %s } } if (d) *d = 0;"%(SK,SK,PU,PU,PU,SK,PU),):
 O.append(('',w)); O.append(('',w.replace('if (d && n > 0) { *d++ = *s; n--; } s++;','{ if (d && n > 0) { *d++ = *s; n--; } } s++;').replace('*s == 46 && s[1] == 46 && s[2]','s[0] == 46 && s[1] == 46 && s[2]')))
A('00ab5204','const char* s, char* d, int n','PKcPci',O,'void',800)
h='extern "C" u32 fn_00bc8710(const char*);\n'+stub('void','stub_00ab53a8','char*, const char*, int')
O=[(h,"d[0] = 0; if (a) stub_00ab53a8(d, a, 512); if (b) stub_00ab53a8(d, b, 512); if (c) { if (d[0]) { char x = d[fn_00bc8710(d) - 1]; if (x != 47 && x != 92 && x != 58) { char* q = d + fn_00bc8710(d); q[0] = 47; q[1] = 0; } } stub_00ab53a8(d, c, 512); } if (e) stub_00ab53a8(d, e, 512);"),
(h,"d[0] = 0; if (a) stub_00ab53a8(d, a, 512); if (b) stub_00ab53a8(d, b, 512); if (c) { if (d[0]) { char* q = d + fn_00bc8710(d) - 1; if (*q != 47 && *q != 92 && *q != 58) { q = d + fn_00bc8710(d); q[1] = 0; q[0] = 47; } } stub_00ab53a8(d, c, 512); } if (e) stub_00ab53a8(d, e, 512);")]
A('00ab5408','char* d, const char* a, const char* b, const char* c, const char* e','PcPKcS1_S1_S1_',O,'void',800)
