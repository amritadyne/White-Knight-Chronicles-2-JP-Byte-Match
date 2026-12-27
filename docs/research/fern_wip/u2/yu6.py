exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h0='''struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
struct En { u64 m_0; int y[2]; u64 m_16; s64 m_24; u64 m_32; u64 m_40, m_48; }; struct Fc { VT int q; int m_8; char z[140]; char m_152[24]; char m_176[40]; u8 m_216, m_217, m_218, m_219; u32 m_220, m_224; En* m_228; u8 m_232; int m_236, m_240; s64 m_248; int m_256, m_260; s64 m_264; };
extern "C" { extern void* const g_01365f40_[]; void fn_00adf308(void*, const char*); void fn_00ae022c(void*, const char*); void fn_00bc80a0(void*, int, u32); void fn_00adea8c(const char*, ...); BC }
'''
bc={'e':'void fn_00ac8550(void*, const char*, const char*);','s':''}
for b in 'es':
 h=h0.replace('BC',bc[b]).replace('VT','const void* vt;')
 fn='fn_00ac8550' if b=='e' else 'stub_00ac8550'
 if b=='s': h+=stub('void','stub_00ac8550','void*, const char*, const char*')
 al='p->m_228 = (En*)g_0141c5d8_.m_8->v0((n * 56) & ~7, 0x100b0103, 0, 0); if (p->m_228) fn_00bc80a0(p->m_228, 0, (p->m_224 * 56) & ~7); if (!p->m_228) { fn_00adea8c("cache(%lux%lu) failed to initialize: couldn\'t allocate %lu bytes\\n", p->m_224, p->m_220, (u32)(p->m_224 * 56)); p->m_216 = 1; }'
 for ini in ('p->m_8 = 0x63616368; p->m_216 = 0; p->m_217 = 0; p->m_218 = 0; p->m_219 = 1; p->m_220 = k; p->m_224 = n; p->m_228 = 0; p->m_232 = 0; p->m_236 = -1; p->m_240 = 0; p->m_248 = 0; p->m_256 = 0; p->m_260 = 0; p->m_264 = 0;','p->m_216 = 0; p->m_217 = 0; p->m_218 = 0; p->m_219 = 1; p->m_220 = k; p->m_224 = n; p->m_228 = 0; p->m_232 = 0; p->m_236 = -1; p->m_240 = 0; p->m_248 = 0; p->m_256 = 0; p->m_260 = 0; p->m_264 = 0; p->m_8 = 0x63616368;'):
  O.append((h,'%s(p, "cache", s); p->vt = g_01365f40_; fn_00ae022c(p->m_152, "cache_rwlock"); fn_00adf308(p->m_176, "cache_fillFunnel"); '%fn+ini+al))
A('00ab7e18','Fc* p, const char* s, u32 n, u32 k','P2FcPKcjj',O,'void',1200)
A('00ab79b8','Fc* p, const char* s, u32 n, u32 k','P2FcPKcjj',O,'void',300)
O=[]
h=h0.replace('BC','extern void* z_; ').replace('VT','virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void aa(); virtual void ab(); virtual void ac(); virtual void ad(); virtual void ae(int);')+'extern "C" { void fn_00acefb0(u64*, const char*); void fn_00ad94c0(const char*, u64, u64, int, const char*); }\n'
h=h.replace('u64 m_32;','u64 m_32a : 2; u64 m_32 : 62;')
for bf in ('p->m_228[i].m_32a = 0; p->m_228[i].m_32 = 0;',):
 for sx in ('p->m_228[i].m_0 = 2; p->m_228[i].m_24 = 0; ',):
  O.append((h.replace('int y[2]; u64 m_16','u64 y; u64 m_16').replace('struct En { u64 m_0','struct En { int m_0; int y0'),'if (g_0141c5d8_.m_24 & 2) fn_00ad94c0(p->m_217 ? "HDD cache" : "RAM cache", p->m_228[i].m_24, p->m_228[i].m_32, i, w); '+sx+bf+' fn_00acefb0(&p->m_228[i].m_40, 0); p->ae(i);'))
A('00ab7fc0','Fc* p, int i, const char* w','P2FciPKc',O,'void',1200)
