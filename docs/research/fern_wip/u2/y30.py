exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
T=open(S+'/u2/y26.py').read(); LS='struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; };\n'
ns={}; exec('LS=%r\n'%LS+T[T.index("t=LS+"):T.index("for h in (t,")],ns); h=ns['t'].replace('extern Sg g_01538a80_;','')+'Sg g_01538a80_;\n'
I='g_01538a80_.m_%d.l.p = g_01538a80_.m_%d.l.n = &g_01538a80_.m_%d.l; g_01538a80_.m_%d.m_8 = -1; g_01538a80_.m_%d.m_12 = 0; '
b=(h,'fn_00bc80a0(&g_01538a80_, 0, 76); fn_00aa5bb0(cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (char*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); if (!g_01538a80_.m_4) return 0; '+I%((28,)*5)+I%((12,)*5)+' fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1;')
V=[b]
CALL='fn_00aa5bb0(cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64);'
for pre,cl in (('static inline void gp(u32 c, const char* k, int* o, int d) { fn_00aa5bb0(c, k, o, d); }\n','gp(cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64);'),('static inline void gp(int* o, u32 c, const char* k, int d) { fn_00aa5bb0(c, k, o, d); }\n','gp(&g_01538a80_.m_8, cfg, "sgx-res-nslot", 64);'),('static inline void ini(Sg* g, u32 c) { fn_00aa5bb0(c, "sgx-res-nslot", &g->m_8, 64); }\n','ini(&g_01538a80_, cfg);')):
  V.append((b[0]+pre,b[1].replace(CALL,cl)))
V.append((b[0],'Sg* g = &g_01538a80_; '+b[1].replace('&g_01538a80_.m_8, 64','&g->m_8, 64')))
V.append((b[0],'Sg* g = &g_01538a80_; '+b[1].replace('g_01538a80_.','g->').replace('fn_00bc80a0(&g_01538a80_','fn_00bc80a0(g')))
V.append((b[0].replace('(u32, const char*, int*, int)','(u32, const char*, u32, int)'),b[1].replace('&g_01538a80_.m_8, 64','(u32)&g_01538a80_.m_8, 64')))
V.append((b[0].replace('void fn_00aa5bb0(','int fn_00aa5bb0('),b[1]))
V.append((b[0].replace('(u32, const char*, int*, int)','(u32, const char*, void*, u32)'),b[1]))
G('00a97090','u32 cfg','j',V,'int')
G('00a97090','int cfg','i',V,'int')
G('00a97090','const char* cfg','PKc',[(x.replace('(u32, const char*','(const char*, const char*').replace('gp(u32 c','gp(const char* c').replace('u32 c)','const char* c)'),y) for x,y in V],'int')
t=open(S+'/u2/y13.py').read(); exec(t[t.index("SN='''"):t.index("H=SN")])
t=open(S+'/u2/y14.py').read(); exec(t[t.index("LL='''"):t.index("RM='''")])
X=SN+LL+'Sg g_01538b14_;\nextern "C" { void fn_00bc80a0(void*, int, u32); void fn_00aa5bb0(u32, const char*, int*, int); int fn_00aa6780(int, int); void fn_00aa4abc(Ls*, char*, int, int); }\n'
O=[]
for P0 in ('g_01538b14_.m_44 = 4096; g_01538b14_.m_48 = 4096; ','g_01538b14_.m_48 = g_01538b14_.m_44 = 4096; ','g_01538b14_.m_44 = g_01538b14_.m_48 = 4096; ','g_01538b14_.m_48 = 4096; g_01538b14_.m_44 = 4096; '):
 for lp in list(itertools.permutations(('e->a = 4096;','e->b = 4096;','e->c = 0;','e->d = n - 1;')))+[('e->a = e->b = 4096;','e->c = 0;','e->d = n - 1;'),('e->b = e->a = 4096;','e->c = 0;','e->d = n - 1;')]:
   i4='g_01538b14_.m_4.p = g_01538b14_.m_4.n = &g_01538b14_.m_4; g_01538b14_.m_12 = -1; g_01538b14_.m_16 = 0; '
   i20='g_01538b14_.m_20.p = g_01538b14_.m_20.n = &g_01538b14_.m_20; g_01538b14_.m_28 = -1; g_01538b14_.m_32 = 0; '
   for ls in (i4+i20,i20+i4):
    O.append((X,'fn_00bc80a0(&g_01538b14_, 0, 700); int n; fn_00aa5bb0(cfg, "sgx-snd-nslot", &n, 128); %s for (int i = 0; i < 32; i++) { Se* e = (Se*)&g_01538b14_.m_52[i]; %s } g_01538b14_.m_40 = n; int p = fn_00aa6780(n * 576, 1); g_01538b14_.m_36 = (char*)p; if (!p) return 0; %s fn_00aa4abc(&g_01538b14_.m_20, (char*)p, g_01538b14_.m_40, 576); g_01538b14_.m_0 = 1; return 1;'%(P0,' '.join(lp),ls)))
G('00aa0cf8','u32 cfg','j',O,'int',w=700)
