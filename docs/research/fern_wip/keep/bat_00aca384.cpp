struct Nm { u32 s, h; Nm() : s(0), h(0) {} Nm(s8 k) : s(k), h(0) {} }; struct V { u32 a, b, c; u64 d; u32 e; V() { b = 0; d = 0; a = 0; e = 0; c = 0; } };
struct X { u32 z[12]; u32 st; Nm nm; u32 z1[3]; Nm n72; V v; u32 z2[10]; u32 w152; u32 z3[15]; u32 w216, m0, m1; X(u32 k); };
X::X(u32 k) : st(0), nm(), n72(), v(), m0(0x46494f53), m1(0x6f626a20) { nm.s = k; w152 = 0; w216 = 0; }
// as ._ZN1XC1Ej 00aca384