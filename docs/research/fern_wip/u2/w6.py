exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
def LL(g,b,k,src,l,fmt,*a): return 'if (%s[0] & %s) fn_%s(%s[0], "d:/prj/sgx/newsgsys/source/%s", %d, "%s"%s);'%(g,b,k[0],k[1],src,l,fmt,''.join(', '+x for x in a))
T8='struct Th { void* m_0; int y; void* m_8; signed char m_12, m_13; char x[2]; int m_16; void *m_20, *m_24; }; struct Gd { char z[268]; void* m_268; }; extern Gd g_01534ce0_; extern int g_0141b690_[]; extern "C" { int fn_00aa5b28(const char*, ...); void fn_00a93008(void*, int); void fn_00a891c0(); void fn_00a90464(void*); }\n'
H=T8+stub('void','stub_00a8cf7c','void*, void*, void*')
A='if (g_0141b690_[0] & 4) fn_00aa5b28(" started sound task thread\\n"); '; B=' if (g_0141b690_[0] & 4) fn_00aa5b28(" finished sound task thread\\n"); return 0;'
C='if (!t->m_16) stub_00a8cf7c(t->m_8, t->m_20, t->m_24); fn_00a93008(g_01534ce0_.m_268, 1); t->m_13 = %s; fn_00a891c0(); fn_00a90464(g_01534ce0_.m_268);'
O=[]
D='if (!t->m_16) stub_00a8cf7c(t->m_8, t->m_20, t->m_24);'
for d in ('switch (t->m_16) { case 0: stub_00a8cf7c(t->m_8, t->m_20, t->m_24); }','if (__builtin_expect(t->m_16 == 0, 1)) stub_00a8cf7c(t->m_8, t->m_20, t->m_24);','if (t->m_16) ; else stub_00a8cf7c(t->m_8, t->m_20, t->m_24);','if ((u32)t->m_16 < 1) stub_00a8cf7c(t->m_8, t->m_20, t->m_24);'):
  for x in ('s8 e; while (fn_00a93008(t->m_0, 1), (e = t->m_12) == 0) { %s }'%(C%'e'),'goto in; do { %s in: fn_00a93008(t->m_0, 1); } while (t->m_12 == 0);'%(C%'0'),'for (;;) { fn_00a93008(t->m_0, 1); s8 e = t->m_12; if (e) break; %s }'%(C%'e')):
    O.append('Th* t = (Th*)p; '+A+x.replace(D,d)+B)
E('00a8dbe8','void* p','Pv',O,'void*')
H='struct Hh { int z[3]; int m_12; char y[273]; u8 m_289; char x[286]; }; struct Gh { int z[9]; Hh* m_36; int m_40; }; extern Gh g_01538b14_; extern int g_0141b690_[]; extern void* g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);\n'
L=LL('g_0141b690_','2',('00aa5d44','g_01431570_'),'sgx/sgxsnd.c',106,'sgxSnd%s unknown ID (%d)\\n','s','n')
E('00a9c78c','int n, const char* s','iPKc',['if (n >= 0 && n < g_01538b14_.m_40) { Hh* h = &g_01538b14_.m_36[n]; if ((h->m_12 & 1) && !(h->m_289 & 2)) return h; } if (s) { %s } return 0;'%L,'Hh* h; if (n < 0 || n > g_01538b14_.m_40 - 1 || !((h = &g_01538b14_.m_36[n])->m_12 & 1) || (h->m_289 & 2)) { if (s) { %s } return 0; } return h;'%L],'Hh*')
H='struct Ct { int m_0; int a, b; int m_12; }; struct Gc { int z; Ct* m_4; int m_8, m_12; }; extern Gc g_0153abd0_; extern int g_0141c3d0_[], x_; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" { int fn_00aacba8(); void fn_00ab5c10(void*, const char*, int, const char*, ...); }\n'
L=LL('g_0141c3d0_','1',('00ab5c10','g_014324a8_'),'sgsfile/filectxt.c',269,"'%sPopContext' context stack underflow\\n",'g_014324b0_[0]')
IN=' int id = fn_00aacba8(); for (int i = 0; i < g_0153abd0_.m_8; i++) { Ct* c = &g_0153abd0_.m_4[i]; if (c->m_0 == id) return c; } return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }\n'
H+=IN
O=[]; H0=H[:-len(IN)]
for hd in ('Ct* v = g_0153abd0_.m_4; for (int i = 0; i < g_0153abd0_.m_8; i++) { if (v[i].m_0 == id) return &v[i]; } return &g_0153abd0_.m_4[g_0153abd0_.m_12];','for (int i = 0; i < g_0153abd0_.m_8; i++) { if (g_0153abd0_.m_4[i].m_0 == id) return &g_0153abd0_.m_4[i]; } return &g_0153abd0_.m_4[g_0153abd0_.m_12];','Ct* c = 0; int i = 0; while (i < g_0153abd0_.m_8) { c = &g_0153abd0_.m_4[i]; if (c->m_0 == id) return c; i++; } return &g_0153abd0_.m_4[g_0153abd0_.m_12];'):
 H=H0+'static inline Ct* fc() { int id = fn_00aacba8(); '+hd+' }\n'
 for r in('int','s64'): E('00aa9c3c','','v',['Ct* c = fc(); if (c->m_12 > 0) { c->m_12--; return 1; } %s return 0;'%L,'Ct* c = fc(); if (c->m_12 <= 0) { %s return 0; } c->m_12--; return 1;'%L,'Ct* c = fc(); int r; if (c->m_12 <= 0) { %s r = 0; } else { c->m_12--; r = 1; } return r;'%L],r)
H='struct Sl; int fn_z(); struct Sl { int m_0; u8 m_4, a, b, m_7, m_8; char z[663]; int m_672; int m_676; }; struct Gs { int z; Sl* m_4; int m_8; }; extern Gs g_0153d1d0_; extern int g_0141c3d0_[], x_; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" { void fn_00ab5c10(void*, const char*, int, const char*, ...); void fn_00ab22f0(Sl*, int, int, int, int, int); }\n'+stub('void','stub_00ab0ad0','Sl*')+stub('void','stub_00ab22f0','Sl*, int, int, int, int, int')
L=LL('g_0141c3d0_','1',('00ab5c10','g_014324a8_'),'sgsfile/fileslot.c',237,"'%s%s' unknown file handle ID (%d)\\n",'g_014324b0_[0]','"CloseAsync"','n')
O=[]
for q in ('s->m_7 == 1','(s8)s->m_7 == 1'):
 for so in ('s->m_672 = a; s->m_676 = b; s->m_8 = 1; s->m_7 = 1;','s->m_7 = 1; s->m_8 = 1; s->m_672 = a; s->m_676 = b;','s->m_672 = a; s->m_676 = b; s->m_7 = 1; s->m_8 = 1;'):
  O.append('Sl* s; if (n < 0 || n > g_0153d1d0_.m_8 - 1 || !(s = &g_0153d1d0_.m_4[n])->m_4 || %s) { %s return; } %s stub_00ab0ad0(s); stub_00ab22f0(s, 1, 5, 0, 0, 0);'%(q,L,so))
E('00ab4f48','int n, int a, int b','iii',O)

HB=SY+'struct Sp { int m_0; char a[380]; int m_384; char b[124]; char m_512[4096]; void* m_4608; int x; s64 m_4616; void* m_4624; char c[108]; }; extern int g_0141b690_[]; extern "C" { void fn_0105afe8(); int fn_00aa5b28(const char*, ...); void fn_010594c8(void*); void fn_01059288(void*, int); void bc80a0_(void*, int, int) __asm__("memset"); }\n'
H=HB+'extern Sp g_01537780_;\n'+stub('void','stub_00a9259c','void*')
E('00a92a44','','v',['if (g_01537780_.m_384) { void* s = g_01537780_.m_512; if (g_01537780_.m_0 == (int)s) { if (g_0141b690_[0] & 4) fn_00aa5b28(" terminate SPURS\\n"); stub_00a9259c(s); fn_010594c8(s); g_01537780_.m_0 = 0; } __builtin_memset(&g_01537780_.m_384, 0, 4352); }'])
H=H.replace('extern Sp','Sp')
E('00a92a44','','v',['if (g_01537780_.m_384) { void* s = g_01537780_.m_512; if (g_01537780_.m_0 == (int)s) { if (g_0141b690_[0] & 4) fn_00aa5b28(" terminate SPURS\\n"); stub_00a9259c(s); fn_010594c8(s); g_01537780_.m_0 = 0; } __builtin_memset(&g_01537780_.m_384, 0, 4352); }'])
H='struct Fm { char z[12]; int m_12; }; '+stub('Fm*','stub_00a95398','int, s64, int')+stub('int','stub_00a959b4','Fm*, s64, int')
H=H.replace('struct Fm','typedef long long s64; struct Fm')
O=[]
for sw in ('(r << 24) | ((r << 8) & 0xff0000) | (r >> 24) | ((r >> 8) & 0xff00)','((r >> 24) & 0xff) | ((r >> 8) & 0xff00) | ((r << 8) & 0xff0000) | (r << 24)'):
  O.append('Fm* m = stub_00a95398(a, b, 0); if (!m) return -1.0f; u32 r = m->m_12; r = (int)(%s); int q = n; if (x) q = stub_00a959b4(m, n, y); return (double)q / (int)(r);'%sw)
E('00a95be4','int a, int b, s64 n, int x, int y','iixii',O,'double')
F=LL('g_0141b690_','1',('00aa5d44','g_0143156c_'),'sgx/sgxvo.c',178,'invalid category range (%d,%d,%d,%d)\\n','a','b','c','d')
H='struct Vc { int a, b, c, d; }; struct Vv { char z[12]; int m_12, m_16; char y[120]; Vc m_140[32]; }; extern Vv g_01539b38_; extern int g_0141b690_[]; extern void* g_0143156c_[]; extern "C" void fn_00aa5d44(void*, int, const char*, int, const char*, ...);\n'.replace('void*, int, const','void*, const')
O=[]
for mm in ('int l = g_01539b38_.m_12, h = g_01539b38_.m_16;',):
  for o in ('c + l < l || c + l > h || d + l < l || d + l > h','l > c + l || h < c + l || l > d + l || h < d + l'):
    for st in ('v->b = d + l - (c + l) + 1;',):
      O.append('if (a >= 32u || b || c > d) { %s return; } '%F+mm+' if (%s) { %s return; } Vc* v = &g_01539b38_.m_140[a]; v->d = c + l; v->c = d + l - (c + l) + 1; v->a = c + l; v->b = d + l;'%(o,F))
      O.append('int s, e; if (a < 32u && b == 0 && c <= d && g_01539b38_.m_12 <= (s = c + g_01539b38_.m_12) && g_01539b38_.m_16 >= s && g_01539b38_.m_12 <= (e = d + g_01539b38_.m_12) && g_01539b38_.m_16 >= e) { Vc* v = &g_01539b38_.m_140[a]; v->d = s; v->c = e - s + 1; v->a = s; v->b = e; } else { %s }'%F)
E('00aa7eac','int a, int b, int c, int d','iiii',O)
