exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
AL='struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;\n'
EN='struct En { u64 m_0; u64 y; u64 m_16; s64 m_24; u32 m_32a : 1; u32 m_32b : 1; u32 m_32 : 30; u32 m_36; u64 m_40, m_48; };\n'
O=[]
for vt in ('virtual void aa(int, const char*);','virtual int aa(int, const char*);'):
 h=EN+'struct Fc { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void b0(); virtual void b1(); virtual void b2(); %s char z[148]; char m_152[68]; u32 m_220; int m_224; En* m_228; }; extern "C" { void fn_00adeb80(void*); void fn_00adead4(void*); }\n'%vt+stub('int','stub_00ab7110','Fc*, int')
 for b in ('if ((s64)p->m_224 * p->m_220 <= n) { p->a7(); return; } fn_00adeb80(p->m_152); s64 t = 0; for (int i = 0; n > t && i < p->m_224; i++) { int k = stub_00ab7110(p, 0); En* e = &p->m_228[k]; if (e->m_0 - 2 <= 1) break; t += e->m_32; p->aa(k, "cache-flushprt"); } fn_00adead4(p->m_152);','if (n >= (s64)p->m_224 * p->m_220) { p->a7(); } else { fn_00adeb80(p->m_152); s64 t = 0; for (int i = 0; t < n && i < p->m_224; i++) { int k = stub_00ab7110(p, 0); if (p->m_228[k].m_0 - 2 <= 1) break; t += p->m_228[k].m_32; p->aa(k, "cache-flushprt"); } fn_00adead4(p->m_152); }'):
  O.append((h,b))
A('00ab8508','Fc* p, s64 n','P2Fcx',O,'void',900)
O=[]
for r in ('bool','u8'):
 for r2 in ('bool','u8','int'):
  h='struct Fc;\n'+stub('void','stub_00ac7a50','char*, const char*, int')+stub(r2,'stub_00ab8688','Fc*, const char*, s64, s64')
  O.append((h,'RT: %s; char b[256]; stub_00ac7a50(b, s, 256); return stub_00ab8688(p, b, x, y);'.replace('RT: %s; ','')))
A('00ab8848','Fc* p, const char* s, s64 x, s64 y','P2FcPKcxx',O,'u8',900)
A('00ab8848','Fc* p, const char* s, s64 x, s64 y','P2FcPKcxx',O,'bool',300)
O=[]
IS='static inline int ga(volatile int* p) { int r = *p; __asm__ volatile ("isync" : : : "memory"); return r; }\nstatic inline s64 gl(volatile s64* p) { s64 r = *p; __asm__ volatile ("isync" : : : "memory"); return r; }\n'
h=IS+'struct Fc { char z[240]; int m_240; int y; s64 m_248; int m_256, m_260; s64 m_264; }; extern "C" { void fn_00ac77d4(s64, float*, const char**); int fn_00bcdc20(char*, u32, const char*, ...); void fn_00adea8c(const char*, ...); }\n'
FM='"%s statistics:\\n  Cache hits:   %-8lu (%s)\\n  Cache misses: %-8lu (%s)\\n"'
sb='struct Sb { float f; const char* u; char b[100]; Sb(s64 v) { fn_00ac77d4(v, &f, &u); fn_00bcdc20(b, 100, "%0.1f%s", f, u); b[99] = 0; } };\n'
fmt=open(S_+'/fmt8b9c').read() if __import__('os').path.exists((S_:=__import__('os').environ['S'])+'/fmt8b9c') else FM
O.append((h+sb,'Sb a(gl(&p->m_248)); Sb b(gl(&p->m_264)); fn_00adea8c(%s, n, (u32)ga(&p->m_240), a.b, (u32)ga(&p->m_256), (u32)ga(&p->m_260), b.b);'%FM))
A('00ab8b9c','Fc* p, const char* n','P2FcPKc',O,'void',900)
O=[]
h=AL+'struct Fc { const void* vt; char z[268]; void* m_272; }; extern "C" { extern void* const g_01365ee8_[]; extern u8 g_0141c61c_; void fn_00ab6ca0(void*, u32, u32); }\n'+stub('void','stub_00ab8b9c','Fc*, const char*')+stub('void','stub_00ab7904','Fc*')
E='stub_00ab7904(p); fn_00ab6ca0(p, 0x10000100, 3);'
for d in ('if (__builtin_expect(p->m_272 != 0, 1))','if (p->m_272)'):
 O.append((h,'p->vt = g_01365ee8_; %s g_0141c5d8_.m_8->v4(p->m_272, 0x100c010c, 0, 0); if (!g_0141c61c_) stub_00ab8b9c(p, "RAM cache"); '%d+E))
A('00ab8cd4','Fc* p','P2Fc',O,'void',900)
O=[]
h=AL+'struct Ba; struct Fc { const void* vt; char z[280]; void* m_284; char y[260]; void* m_548; void* m_552; char m_556[4]; char m_560[40]; void* m_600; void* m_604; }; extern "C" { extern void* const g_01365e90_[]; extern u8 g_0141c61c_; void fn_00ab6ca0(void*, u32, u32); void fn_00aca6b4(Ba*, s64); void fn_00adfefc(void*); }\n'+stub('void','stub_00ab8b9c','Fc*, const char*')+stub('void','stub_00ab7904','Fc*')
for ad in ('extern "C" Ba* fn_00ad404c(void*, int, void*);\n',stub('Ba*','stub_00ad404c','void*, int, void*')):
 q='stub_00ad404c' if 'static' in ad else 'fn_00ad404c'
 F=lambda k:'if (__builtin_expect(p->m_%d != 0, 1)) { g_0141c5d8_.m_8->v4(p->m_%d, 0x100d010c, 0, 0); p->m_%d = 0; } '%(k,k,k)
 K=lambda k:'if (__builtin_expect(p->m_%d != 0, 1)) { fn_00aca6b4(%s(p->m_284, 0, p->m_%d), 0); p->m_%d = 0; } '%(k,q,k,k)
 O.append((h+ad,'p->vt = g_01365e90_; '+F(600)+F(604)+K(552)+K(548)+'if (!g_0141c61c_) stub_00ab8b9c(p, "Scheduler cache"); fn_00adfefc(p->m_560); '+E))
A('00abb03c','Fc* p','P2Fc',O,'void',900)
