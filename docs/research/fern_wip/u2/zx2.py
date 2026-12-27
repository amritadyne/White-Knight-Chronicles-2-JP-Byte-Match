from alt import *
s=src('00a3ddc8'); c='if (x && x != g_01533e90_.m_12)'
E='static inline int ne(void* a, void* b) { return a != b; }\nstatic inline bool nr(void* const& a, void* const& b) { return a != b; }\n'
t=s.replace('void f(',E+'void f(')
V=[t.replace(c,x) for x in ('if (x && ne(x, g_01533e90_.m_12))','if (x && ne(g_01533e90_.m_12, x))','if (x && nr(x, g_01533e90_.m_12))','if (x && nr(g_01533e90_.m_12, x))','if (x && *&x != *(void* volatile*)&g_01533e90_.m_12)','if (x) if (x != g_01533e90_.m_12)')]
V+=[s.replace('extern "C" { extern Gt g_01533e90_; }','Gt g_01533e90_ = {0};'),s.replace('extern "C" { extern Gt g_01533e90_; }','extern "C" { extern Gt g_01533e90_[]; }').replace('g_01533e90_.','g_01533e90_->'),s.replace(c,'if (x) { void* y = g_01533e90_.m_12; if (y != x)').replace('dd4c();','dd4c(); }'),s.replace(c+' fn_00a3dd4c(); g_01533e90_.m_12 = x;','Gt* q = &g_01533e90_; if (x && x != q->m_12) fn_00a3dd4c(); q->m_12 = x;'),s.replace(c+' fn_00a3dd4c();','if (x) { if (x == g_01533e90_.m_12) goto e; fn_00a3dd4c(); } e:'),s.replace('extern "C" void fn_00a3dd4c();',stub_ if 0 else 'static void __attribute__((noinline)) stub_00a3dd4c() { __asm__ volatile ("" : : : "memory"); }').replace(' fn_00a3dd4c();',' stub_00a3dd4c();')]
run('00a3ddc8',V,500)
s=src('00a41c68'); c='if (k > g_015346b8_.m_24) return 1003;'; assert c in s
V=[]
for x in ('u32 l; l = g_015346b8_.m_24; if (k > l) return 1003;','if (gt(k, g_015346b8_.m_24)) return 1003;','if (gr(k, g_015346b8_.m_24)) return 1003;','if (k > *(volatile u32*)&g_015346b8_.m_24) return 1003;','if ((s64)k > (s64)g_015346b8_.m_24) return 1003;','if (k >= g_015346b8_.m_24 + 1) return 1003;'):
 V.append(s.replace(c,x).replace('u32 f(','static inline int gt(u32 a, u32 b) { return a > b; }\nstatic inline bool gr(const u32& a, const u32& b) { return a > b; }\nu32 f('))
d='extern "C" { extern Bk g_015346b8_; }'; assert d in s
V+=[s.replace(d,'Bk g_015346b8_ = {0};'),s.replace(d,'extern "C" Bk g_015346b8_ = {0};').replace('int* m_16','u32* m_16')]
V+=[s.replace('u32 k = g_015346b8_.m_16[n];',x) for x in ('int k = g_015346b8_.m_16[n];','u32* q = (u32*)&g_015346b8_.m_16[n]; u32 k = *q;')]
run('00a41c68',V,500)
s=src('00a3e0ac'); print(re.findall(r'struct Sq [^;]*;[^}]*}',s)); m=re.search(r'struct Sq \{[^}]*\};',s)
V=[s.replace(m[0],x) for x in ('struct Sq { int a, b; };','struct Sq { u64 v; };','struct Sq { u8 c[8]; };','struct Sq { u32 a:8, b:24; u32 c; };','struct Sq { u16 a[4]; };','struct Sq { int v[2]; };','struct Sq { u64 v; } __attribute__((packed));')]
r='*(u64*)&k'; assert r in s
V+=[x.replace(r,'F5(k)').replace('u32 f(','typedef u64 __attribute__((may_alias)) ua; static inline u64 F5(const Sq& p) { return *(const ua*)&p; }\nu32 f(') for x in V]
run('00a3e0ac',V,500)
