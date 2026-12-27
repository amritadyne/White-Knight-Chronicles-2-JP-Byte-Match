exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
H='struct At { int a, b; u8 c; }; extern "C" { void* fn_00aa6780(int, int); int fn_0105afe8(void*, At*); }\n'+stub('void','stub_00a92840','void*')
Z=[' '.join(z) for z in itertools.permutations(('t.a = 2;','t.b = 16;','t.c = 0;'))]
E('00a928e4','','v',['At t; '+z+' void* p = fn_00aa6780(24, 1); if (!p || fn_0105afe8(p, &t) != 0) { stub_00a92840(p); p = 0; } return p;' for z in Z]+['At t = { 2, 16, 0 }; void* p = fn_00aa6780(24, 1); if (!p || fn_0105afe8(p, &t) != 0) { stub_00a92840(p); p = 0; } return p;'],'void*')
H='typedef long long s64; struct Ev { s64 a, b, c, d; void z() { a = 0; b = 0; c = 0; d = 0; } }; struct Gp { char z[304]; Ev m_304; char y[4300]; }; Gp g_01537780_; extern "C" void fn_0105b1c8(void*);\n'
O=['if (*(int*)&g_01537780_.m_304) { fn_0105b1c8(&g_01537780_.m_304.b); Ev* e = &g_01537780_.m_304; e->d = 0; e->a = 0; e->b = 0; e->c = 0; }','Ev* e = &g_01537780_.m_304; if (*(int*)&g_01537780_.m_304) { fn_0105b1c8(&g_01537780_.m_304.b); __builtin_memset(e, 0, 32); }','if (*(int*)&g_01537780_.m_304.a) { fn_0105b1c8(&g_01537780_.m_304.b); __builtin_memset(&g_01537780_.m_304.a, 0, 32); }','void* q = &g_01537780_.m_304.b; if (*(int*)&g_01537780_.m_304) { fn_0105b1c8(q); __builtin_memset(&g_01537780_.m_304, 0, 32); }']
E('00a92888','','v',O); H=H.replace('Gp g_0','extern Gp g_0'); E('00a92888','','v',O)
H='struct Fx { int m_0; u16 a, b; }; struct Tf { char z[2176]; float m_2176[2][32]; }; extern const Tf g_011bd1b0_;\n'
O=[]
for sg,ps in (('u32','j'),('u16','t'),('int','i')):
 O=[]
 for c in ('u16 b = b0;','u32 b = (u16)b0;','int b = (u16)b0;','const u16 b = (u16)b0;'):
  for r in ('g_011bd1b0_.m_2176[(b >> 5) & 1][b & 31]','((float*)&g_011bd1b0_)[544 + ((b >> 5) & 1) * 32 + (b & 31)]'):
   O.append('if (!(a | b0)) return false; %s float v = %s; if (o) { o->b = (b >> 5) & 1; o->a = 0; o->m_0 = ((int)(v * 48000.0f) + 7) & ~7; } return true;'%(c,r))
   O.append('bool r = false; if (a | b0) { %s float v = %s; r = true; if (o) { o->a = 0; o->b = ((b >> 5) & 1) * 4; o->m_0 = ((int)(v * 48000.0f) + 7) & ~7; } } return r;'%(c,r))
 E('00a882c0','Fx* o, u32 a, %s b0'%sg,'P2Fxj'+ps,O,'bool')
H='struct Th { void* m_0; int y; void* m_8; signed char m_12, m_13; char x[2]; int m_16; void *m_20, *m_24; }; struct Gd { char z[268]; void* m_268; }; extern Gd g_01534ce0_; extern int g_0141b690_[]; extern "C" { int fn_00aa5b28(const char*, ...); void fn_00a93008(void*, int); void fn_00a891c0(); void fn_00a90464(void*); }\n'+stub('void','stub_00a8cf7c','void*, void*, void*')
A='if (g_0141b690_[0] & 4) fn_00aa5b28(" started sound task thread\\n"); '; B=' if (g_0141b690_[0] & 4) fn_00aa5b28(" finished sound task thread\\n"); return 0;'
C='if (!t->m_16) stub_00a8cf7c(t->m_8, t->m_20, t->m_24); fn_00a93008(g_01534ce0_.m_268, 1); t->m_13 = %s; fn_00a891c0(); fn_00a90464(g_01534ce0_.m_268);'
O=['Th* t = (Th*)p; '+A+x+B for x in ('fn_00a93008(t->m_0, 1); s8 e; while ((e = t->m_12) == 0) { %s fn_00a93008(t->m_0, 1); }'%(C%'e'),'fn_00a93008(t->m_0, 1); while (t->m_12 == 0) { %s fn_00a93008(t->m_0, 1); }'%(C%'0'),'fn_00a93008(t->m_0, 1); s8 e = t->m_12; while (!e) { %s fn_00a93008(t->m_0, 1); e = t->m_12; }'%(C%'e'),'for (;;) { fn_00a93008(t->m_0, 1); if (t->m_12) break; %s }'%(C%'0'),'for (;;) { fn_00a93008(t->m_0, 1); if (t->m_12 == 0) { %s } else break; }'%(C%'0'))]
O+=[o.replace('(!t->m_16)','(t->m_16 == 0)').replace('Th* t','volatile Th* t').replace('(Th*)p','(volatile Th*)p') for o in O]
E('00a8dbe8','void* p','Pv',O,'void*')
