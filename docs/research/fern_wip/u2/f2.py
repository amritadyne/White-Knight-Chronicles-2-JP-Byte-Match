exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
PC='union Pp { struct { int a, b; } s; u64 v; };'; PD='struct Pp { union { struct { int a, b; }; u64 v; }; };'
def V(pp,vt,g,g2): return pp+('struct %s { int z[4]; void* (*m_16)(u32, Pp); void (*m_20)(Pp*, u32); void (*m_24)(Pp*, u32, Pp); int (*m_28)(u32, Pp); Un* (*m_32)(u32, Pp); }; extern "C" { extern const %s %s; extern %s; }\n'%(vt,vt,g,g2))
UN='struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; '
CP=('i.a = n.a; i.b = n.b;','i = n;')
PQ=PD+'struct Pq { int a, b; }; '
def W(ob): return PQ+'struct Ob; struct Vt { int z[3]; void (*m_12)(u32, Pp); Ob* (*m_16)(u32, Pp); int y[2]; s64 (*m_28)(u32, Pp); int x; void (*m_36)(Pp*, u32); }; struct Gq { int z[3]; u32 m_12; }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; extern Gq g_01534a64_; }\n'+ob
K=lambda s: s.replace('V.','g_01354784_.').replace('H.','g_01534a64_.').replace('G.b','g_015349d0_[1]').replace('G.a','g_015349d0_[0]')
OB='struct Ob { char z[104]; Pq m_104; int m_112, y; int m_120, m_124, m_128, m_132; int m_136, m_140, m_144; char w[3052]; Pq m_3200; }; struct Ia { int a, b, c, d; int e, f, g; };\n'
MK='static inline Pp mk(Pq a) { Pp r; r.v = (u32)a.b | ((u64)(u32)a.a << 32); return r; }\n'
HD="exec(open(__import__('os').environ['S']+'/u2/f2.py').read())"
