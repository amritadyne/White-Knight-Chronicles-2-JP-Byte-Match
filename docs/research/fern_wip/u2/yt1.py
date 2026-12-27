exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
AL='struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;\n'
h0=AL+'''struct Pl { Al* a; u32 m_4; u32* m_8; u32 m_12[4]; u32* m_28; u32 m_32, m_36; }; struct Lc { u32 m_0; u8 m_4; char z[295]; };
struct Da { const void* vt; char z[148]; char m_152[24]; char m_176[64]; void* m_240; u8 m_244; char y[71]; int m_316; int x; char w[4]; char m_328[40]; char m_368[24]; int m_392; char v[96]; Pl m_492; u32 pad; char m_536[40]; Lc m_576[8]; };
extern "C" { extern void* const g_01365f98_[]; extern const char g_012072d0_[]; void fn_00adf308(void*, const char*); void fn_00ae022c(void*, const char*); }
'''
h0=h0.replace('u32 pad;','')
B='%s_00ac8550(p, "dearchiver", s); p->vt = g_01365f98_; fn_00ae022c(p->m_152, "dearchiver_rwlock"); fn_00adf308(p->m_176, "dearchiver_readgroup"); p->m_240 = c; p->m_244 = d; p->m_316 = 0; fn_00adf308(p->m_328, "dearchiver_bufferLock"); %s_00adf134(p->m_368, "dearchiver_bufferCond", g_012072d0_, p->m_328); '
B2='fn_00adf308(p->m_536, "dearchiver_lookupCacheLock"); for (int i = 0; i < 8; i++) { p->m_576[i].m_0 = 0; p->m_576[i].m_4 = 0; } '
VI='static inline void ip(Pl* q) { q->a = g_0141c5d8_.m_8; q->m_4 = 0x10630102; q->m_8 = q->m_12; q->m_28 = q->m_12; q->m_32 = 4; q->m_36 = 0; }\nstatic inline void ip2(Pl* q) { q->a = g_0141c5d8_.m_8; q->m_4 = 0x10630102; q->m_8 = q->m_12; q->m_36 = 0; q->m_32 = 4; q->m_28 = q->m_12; }\n'
O=[];Q=[]
for a in ('fn','stub'):
 for b in ('stub','fn'):
  h=h0+VI
  for x,sg in ((a,('void','00ac8550','void*, const char*, const char*')),(b,('void','00adf134','void*, const char*, const char*, void*'))):
   h+= stub(sg[0],'stub_'+sg[1],sg[2]) if x=='stub' else 'extern "C" %s fn_%s(%s);\n'%sg
  h1=h+stub('void','stub_00abf44c','Da*, int, void*, int, void*'); h2=h+stub('void','stub_00abf44c','Da*, void**, void**, void**, void**')
  for n in ('ip','ip2'):
   O.append((h1,B%(a,b)+'p->m_392 = 7; %s(&p->m_492); '%n+B2+'stub_00abf44c(p, 1, &e, 1, &g);'))
   Q.append((h2.replace('void**','void*'),B%(a,b)+'%s(&p->m_492); '%n+B2+'stub_00abf44c(p, e, g, k, l);'))
A('00abf810','Da* p, const char* s, void* e, void* c, bool d, void* g','P2DaPKcPvS2_bS2_',O,'void',900)
A('00abf994','Da* p, const char* s, void* e, void* g, void* c, bool d, void* k, void* l','P2DaPKcPvS2_S2_bS2_S2_',Q,'void',900)
