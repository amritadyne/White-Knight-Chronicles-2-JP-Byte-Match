exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
def LL(g,b,k,src,l,fmt,*a): return 'if (%s[0] & %s) fn_%s(%s[0], "d:/prj/sgx/newsgsys/source/%s", %d, "%s"%s);'%(g,b,k[0],k[1],src,l,fmt,''.join(', '+x for x in a))
T8='struct Th { void* m_0; int y; void* m_8; signed char m_12, m_13; char x[2]; int m_16; void *m_20, *m_24; }; struct Gd { char z[268]; void* m_268; }; extern Gd g_01534ce0_; extern int g_0141b690_[]; extern "C" { int fn_00aa5b28(const char*, ...); void fn_00a93008(void*, int); void fn_00a891c0(); void fn_00a90464(void*); }\n'
H=T8+stub('void','stub_00a8cf7c','void*, void*, void*')
A='if (g_0141b690_[0] & 4) fn_00aa5b28(" started sound task thread\\n"); '; B=' if (g_0141b690_[0] & 4) fn_00aa5b28(" finished sound task thread\\n"); return 0;'
C='if (!t->m_16) stub_00a8cf7c(t->m_8, t->m_20, t->m_24); fn_00a93008(g_01534ce0_.m_268, 1); t->m_13 = %s; fn_00a891c0(); fn_00a90464(g_01534ce0_.m_268);'
O=['Th* t = (Th*)p; '+A+x+B for x in ('s8 e; while (fn_00a93008(t->m_0, 1), (e = t->m_12) == 0) { %s }'%(C%'e'),'while (fn_00a93008(t->m_0, 1), t->m_12 == 0) { %s }'%(C%'0'),'while (fn_00a93008(t->m_0, 1), !t->m_12) { %s }'%(C%'t->m_12'))]
E('00a8dbe8','void* p','Pv',O,'void*')
H='struct Hh { int z[3]; int m_12; char y[273]; u8 m_289; char x[286]; }; struct Gh { int z[9]; Hh* m_36; int m_40; }; extern Gh g_01538b14_; extern int g_0141b690_[]; extern int g_01431570_[]; extern "C" void fn_00aa5d44(int, const char*, int, const char*, ...);\n'
L=LL('g_0141b690_','2',('00aa5d44','g_01431570_'),'sgx/sgxsnd.c',106,'sgxSnd%s unknown ID (%d)\\n','s','n')
E('00a9c78c','int n, const char* s','iPKc',['if (n >= 0 && n < g_01538b14_.m_40) { Hh* h = &g_01538b14_.m_36[n]; if ((h->m_12 & 1) && !(h->m_289 & 2)) return h; } if (s) { %s } return 0;'%L,'Hh* h; if (n < 0 || n > g_01538b14_.m_40 - 1 || !((h = &g_01538b14_.m_36[n])->m_12 & 1) || (h->m_289 & 2)) { if (s) { %s } return 0; } return h;'%L],'Hh*')
H='struct Ct { int m_0; int a, b; int m_12; }; struct Gc { int z; Ct* m_4; int m_8, m_12; }; extern Gc g_0153abd0_; extern int g_0141c3d0_[], g_014324a8_[], g_014324b0_[]; extern "C" { int fn_00aacba8(); void fn_00ab5c10(int, const char*, int, const char*, ...); }\n'
L=LL('g_0141c3d0_','1',('00ab5c10','g_014324a8_'),'sgsfile/filectxt.c',269,"'%sPopContext' context stack underflow\\n",'g_014324b0_[0]')
IN='static inline Ct* fc() { int id = fn_00aacba8(); for (int i = 0; i < g_0153abd0_.m_8; i++) { Ct* c = &g_0153abd0_.m_4[i]; if (c->m_0 == id) return c; } return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }\n'
H+=IN
for r in('int','s64'):
 E('00aa9c3c','','v',['Ct* c = fc(); if (c->m_12 > 0) { c->m_12--; return 1; } %s return 0;'%L,'Ct* c = fc(); if (c->m_12 <= 0) { %s return 0; } c->m_12--; return 1;'%L],r)
H='struct Sl { int m_0; u8 m_4, a, b, m_7, m_8; char z[663]; int m_672; int m_676; }; struct Gs { int z; Sl* m_4; int m_8; }; extern Gs g_0153d1d0_; extern int g_0141c3d0_[], g_014324a8_[], g_014324b0_[]; extern "C" { void fn_00ab5c10(int, const char*, int, const char*, ...); void fn_00ab22f0(Sl*, int, int, int, int, int); }\n'+stub('void','stub_00ab0ad0','Sl*')
L=LL('g_0141c3d0_','1',('00ab5c10','g_014324a8_'),'sgsfile/fileslot.c',237,"'%s%s' unknown file handle ID (%d)\\n",'g_014324b0_[0]','"CloseAsync"','n')
O=[]
for q in ('s->m_7 == 1','(s8)s->m_7 == 1'):
 for so in ('s->m_672 = a; s->m_676 = b; s->m_8 = 1; s->m_7 = 1;','s->m_7 = 1; s->m_8 = 1; s->m_672 = a; s->m_676 = b;','s->m_672 = a; s->m_676 = b; s->m_7 = 1; s->m_8 = 1;'):
  O.append('Sl* s; if (n < 0 || n > g_0153d1d0_.m_8 - 1 || !(s = &g_0153d1d0_.m_4[n])->m_4 || %s) { %s return; } %s stub_00ab0ad0(s); fn_00ab22f0(s, 1, 5, 0, 0, 0);'%(q,L,so))
E('00ab4f48','int n, int a, int b','iii',O)
