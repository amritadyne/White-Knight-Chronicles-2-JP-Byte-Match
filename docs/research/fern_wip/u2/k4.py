import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
AL='struct Al { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_;\n'
H=AL+'''struct RB { RB(int) __attribute__((noinline)); virtual ~RB(); void nm(const char*) __attribute__((noinline)); char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; }; struct RC : RB { void* m_272; RC(int); virtual ~RC(); }; extern u8 g_0141c61c_; extern "C" void fn_00adea8c(const char*, u32, u32, u32);
RB::RB(int) { __asm__ volatile ("" : : : "memory"); }
__attribute__((noinline)) RB::~RB() { __asm__ volatile ("" : : : "memory"); }
void RB::nm(const char*) { __asm__ volatile ("" : : : "memory"); }
'''
B0='u32 n = m_224 * m_220; m_272 = g_0141c5d8_.m_8->v0((void*)n, 0x100c010c, 0, 0); if (__builtin_expect(m_272 == 0, 0)) { fn_00adea8c("ramcache(%lux%lu) failed to initialize: couldn\'t allocate %u bytes\\n", m_224, m_220, n); m_216 = 1; }'
go('00ab7b60',[H+'RC::RC(int a) : RB(a) { %s }\n// as ._ZN2RCC1Ei 00ab7b60\n'%B0,H+'RC::RC(int a) : RB(a) { %s }\n// as ._ZN2RCC1Ei 00ab7b60\n'%B0.replace('m_272 = g','void* q = m_272 = g').replace('if (m_272 == 0)','if (!q)')])
go('00ab7c1c',[H+'RC::RC(int a) : RB(a) { %s }\n// as ._ZN2RCC2Ei 00ab7c1c\n'%B0])
for a,k in (('00ab8dc0','D1'),('00ab8e74','D2')):
    go(a,[H+'RC::~RC() { if (__builtin_expect(m_272 != 0, 1)) g_0141c5d8_.m_8->v4(m_272, 0x100c010c, 0, 0); if (!g_0141c61c_) nm("RAM cache"); }\n// as ._ZN2RC%sEv %s\n'%(k,a),H+'RC::~RC() { if (__builtin_expect(m_272 != 0, 1)) g_0141c5d8_.m_8->v4(m_272, 0x100c010c, 0, 0); if (g_0141c61c_) return; nm("RAM cache"); }\n// as ._ZN2RC%sEv %s\n'%(k,a)])
