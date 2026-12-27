from alt import *
G='g_015349c8_.'
run('00a588bc',bodies('00a588bc',[
 'int f(u16 n) { int r = -1; if (g_015349c8_.m_4 == 0) { if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; r = g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); } return r; }',
 'int f(u16 n) { if (g_015349c8_.m_4) goto bad; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; return g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); bad: return -1; }',
 'int f(u16 n) { int r = -1; if (g_015349c8_.m_4) return r; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; r = g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); return r; }',
 'int f(u16 n) { if (!g_015349c8_.m_4) { if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; return g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); } return -1; }',
 'static inline int in(u16 n) { if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; return g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); }\nint f(u16 n) { if (g_015349c8_.m_4) return -1; return in(n); }']))
L='{ int c = 0, n = 0; u64 v; do { r = stub_00a3d134(g_01533e90_.m_4, &n, &v, &c); if (r || !n) break; if (g_01533e90_.m_8) g_01533e90_.m_8(v, c); } while (n); }'
run('00a3d21c',bodies('00a3d21c',[
 'u32 f() { u32 r = 5; if (!g_01533e90_.m_0) return r; %s return r; }'%L,
 'u32 f() { u32 r = 5; if (!g_01533e90_.m_0) goto x; %s x: return r; }'%L,
 'u32 f() { u32 r; if (!g_01533e90_.m_0) return 5; %s return r; }'%L,
 'u32 f() { if (!g_01533e90_.m_0) return 5; u32 r; %s return r; }'%L.replace('do {','for (;;) {').replace('} while (n);','}'),
 'u32 f() { u32 r = 5; if (!g_01533e90_.m_0) return r; %s return r; }'%L.replace('do {','for (;;) {').replace('} while (n);','}')]))
s=src('00a3d774'); print(s[:s.index(' f(')][-700:])
run('00a3d774',bodies('00a3d774',[
 'int f(int* o, u64 v, u32 p) { *o = 0; if (g_01533e90_.m_0) return stub_00a3d614(g_01533e90_.m_4, o, v, p); return 5; }',
 'int f(int* o, u64 v, u32 p) { *o = 0; int r = 5; if (!g_01533e90_.m_0) return r; return stub_00a3d614(g_01533e90_.m_4, o, v, p); }',
 'int f(int* o, u64 v, u32 p) { *o = 0; if (!g_01533e90_.m_0) goto b; return stub_00a3d614(g_01533e90_.m_4, o, v, p); b: return 5; }',
 'struct Pq { int a, b; }; int f(int* o, Pq v, u32 p) { *o = 0; if (!g_01533e90_.m_0) return 5; return stub_00a3d614(g_01533e90_.m_4, o, *(u64*)&v, p); }']))
