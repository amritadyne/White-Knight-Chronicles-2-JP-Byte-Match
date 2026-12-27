exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
V8=open(S+'/u2/v8.py').read(); i=V8.index("CL=', '"); exec(V8[i:V8.index("H=SY+'struct Mm")])
H='typedef long long s64; struct Ev { s64 a, b, c, d; }; struct Gp { char z[304]; Ev m_304; }; extern Gp g_01537780_; extern "C" void fn_0105b1c8(void*);\n'
for g in ('extern Gp','Gp'):
  E('00a92888','','v',[x for x in ('Gp* g = &g_01537780_; if (*(int*)&g->m_304) { fn_0105b1c8((char*)g + 312); Ev* e = &g->m_304; e->d = 0; e->a = 0; e->b = 0; e->c = 0; }','Ev* e = &g_01537780_.m_304; if (*(int*)e) { fn_0105b1c8(&e->b); e->a = 0; e->b = 0; e->c = 0; e->d = 0; }','if (*(int*)&g_01537780_.m_304) { fn_0105b1c8(&g_01537780_.m_304.b); __builtin_memset(&g_01537780_.m_304, 0, 32); }')]); H=H.replace('extern Gp','Gp')
H='struct At { int a, b; u8 c; char z[20]; }; extern "C" { u32 fn_00aa6780(int, int); int fn_0105afe8(void*, At*); }\n'+stub('void','stub_00a92840','void*')
H=H.replace('extern "C" { u32 fn_00aa6780','extern "C" { void* fn_00aa6780')
E('00a928e4','','v',[x for x in ('At t; t.a = 2; t.b = 16; t.c = 0; void* p = fn_00aa6780(24, 1); if (p && fn_0105afe8(p, &t) == 0) return p; stub_00a92840(p); return 0;','At t; t.a = 2; t.b = 16; t.c = 0; void* p = fn_00aa6780(24, 1); if (!p || fn_0105afe8(p, &t) != 0) { stub_00a92840(p); p = 0; } return p;','At t; t.a = 2; t.b = 16; t.c = 0; void* p = fn_00aa6780(24, 1); if (p) { if (fn_0105afe8(p, &t) == 0) return p; } stub_00a92840(p); return 0;')],'void*')
H=SY+'static inline s64 us(u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", %s); return r3; }\n'%CL
E('00a935d8','double t','d',['us((s64)(t * 1000.0f * 1000.0f));','us((s64)(t * 1000.0 * 1000.0));','sy1(141, (s64)(t * 1000.0f * 1000.0f));'])
H='struct Hh { int z[3]; int m_12; char y[273]; u8 m_289; char x[286]; }; struct Gh { int z[9]; Hh* m_36; int m_40; }; extern Gh g_01538b14_;\n'
E('00a9c78c','int n, const char* s','iPKc',['if (n >= 0 && n < g_01538b14_.m_40) { Hh* h = &g_01538b14_.m_36[n]; if ((h->m_12 & 1) && !(h->m_289 & 2)) return h; } if (s) %s return 0;'%LG2(SRC+'sgxsnd.c',106,'sgxSnd%s unknown ID (%d)\\n','s','n') if 'SRC' in globals() else 'return 0;'],'Hh*')
H='struct Fx { int m_0; u16 a, b; }; struct T3 { char z[2176]; float m_2176[32][1]; }; extern const float g_011bd1b0_[17][32];\n'
E('00a882c0','Fx* o, u32 a, u32 b','P2Fxjj',['bool r = false; if (a | b) { r = true; }  return r;'],'bool')
O=[]
for c in ('u16 h = (b >> 5) & 1; u16 l = b & 31;','int h = (b >> 5) & 1, l = b & 31;','u32 h = ((u16)b >> 5) & 1; u32 l = (u16)b & 31;'):
  for r in ('g_011bd1b0_[17][h * 32 + l]','g_011bd1b0_[17 + h][l]','((const float*)g_011bd1b0_)[544 + h * 32 + l]'):
    O.append('b |= 0; if (!(b | a)) return false; %s float v = %s; if (o) { o->m_0 = ((int)(v * 48000.0f) + 7) & ~7; o->a = l; o->b = h; } return true;'%(c,r))
E('00a882c0','Fx* o, u32 a, u16 b','P2Fxjt',O,'bool'); E('00a882c0','Fx* o, u32 a, u32 b','P2Fxjj',O,'bool')
H='struct Th { void* m_0; int y; void* m_8; u8 m_12, m_13; char x[2]; int m_16; void *m_20, *m_24; }; struct Gd { char z[268]; void* m_268; }; extern Gd g_01534ce0_; extern int g_0141b690_[]; extern "C" { int fn_00aa5b28(const char*, ...); void fn_00a93008(void*, int); void fn_00a891c0(); void fn_00a90464(void*); }\n'+stub('void','stub_00a8cf7c','void*, void*, void*')
O=[]
for m in ('t->m_12','*(volatile s8*)&t->m_12','(s8)t->m_12'):
  O.append('Th* t = (Th*)p; if (g_0141b690_[0] & 4) fn_00aa5b28(" started sound task thread\\n"); for (;;) { fn_00a93008(t->m_0, 1); s8 e = %s; if (e) break; if (!t->m_16) stub_00a8cf7c(t->m_8, t->m_20, t->m_24); fn_00a93008(g_01534ce0_.m_268, 1); t->m_13 = e; fn_00a891c0(); fn_00a90464(g_01534ce0_.m_268); } if (g_0141b690_[0] & 4) fn_00aa5b28(" finished sound task thread\\n"); return 0;'%m)
E('00a8dbe8','void* p','Pv',O,'void*')
H=''
E('00aa4884','const char* a, const char* b','PKcS0_',['while (*a) { if (!*b || *a != *b) return 0; a++; b++; } return *b == 0;','for (; *a; a++, b++) { if (!*b) return 0; if (*a != *b) return 0; } return *b == 0;','for (; *a; a++, b++) { if (!*b) return 0; if (*a != *b) return 0; } return !(*b != 0);','for (; *a; a++, b++) { if (!*b) return 0; if (*a != *b) return 0; } bool r = *b != 0; return !r;'],'int')
E('00aa4884','const u8* a, const u8* b','PKhS0_',['for (; (s8)*a; a++, b++) { if (!(s8)*b) return 0; if ((s8)*a != (s8)*b) return 0; } bool r = *b != 0; return !r;'],'int')
