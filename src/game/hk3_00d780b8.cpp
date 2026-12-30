#include "wkc2.h"
static inline float fab(float x) { float r; __asm__("fabs %0,%1" : "=f"(r) : "f"(x)); return r; }
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } int i() const { return v; } s8 j() const { return v; } const s8& k() const { return v; } bool eq(int x) const { return v == x; } bool ne(int x) const { return v != x; } bool nb(const hkBool& x) const { return v != x.v; } };
extern const hkBool N0;
enum Ee { E0, E1 };
struct Sm { char v; Sm() {} void operator=(int k) { v = k; } operator int() const { return v; } };
struct Hd { float a, b, c, d; int e; };
struct Qu : Hd { u32 z[3];  bool en; float f36, f40, f44, f48, f52, f56, f60, f64, f68; u16 pr; u8 w; Qu(); } __attribute__((aligned(16)));
struct In { float f0, f4, f8, f12, f16, f20, f24, f28; u16 p32, p34, p36, p38; hkBool b40; u8 b41, b42, b43; };
struct Di { u8 z[6832]; s8 t[10][10]; u8 y[12]; Qu q[8]; float f7584[8]; float f7616, f7620; void go(const In& i) __asm__("xg"); };
struct Sc { Sc() {} ~Sc() {} };
struct V1 { float a; V1(float x) : a(x) {} };
extern "C" void stub_any();
void Di::go(const In& i) {
 f7620 = i.f8; f7616 = i.f12;
 const float g = i.f0 * 0.5f * i.f8 * i.f8;
 { Qu& a = q[1]; a.w = i.b43; a.a = i.f4; a.b = i.f4; a.d = i.f4; if (i.b41) a.d = g * -2.0f; a.c = i.f4; if (i.b42) a.c = -g;
  a.f64 = 3.40282e+38f; a.en = a.e = 0; { const u16 pp = i.p32; a.f36 = -5e+19f; a.f40 = -5e+19f; a.f52 = -1e+19f; a.f56 = -1e+19f; a.pr = pp; } a.f68 = 1.0f; a.f44 = 1.0f; a.f48 = 1.0f; a.f60 = fab(-5e+18f); }
 q[7] = q[1]; q[2] = q[1]; q[3] = q[1]; q[4] = q[1]; q[5] = q[1];
 { Qu& a = q[7]; a.d = i.f4; a.b = i.f4; a.c = i.f4; }
 if (i.b40.k() != 0) { Qu& a = q[2]; a.f36 = -0.5f; a.f40 = -0.5f / (i.f16 - 1.0f); a.f52 = -0.25f; a.f56 = -0.35f / (i.f16 - 1.0f); a.f64 = -a.f40; a.f60 = a.f56 * -0.3f; a.f44 = 5.0f / i.f12; a.f48 = 0.005f / i.f12; a.f68 = a.f40 * -2.0f / i.f12; a.pr = i.p34; a.en = a.e = 1; }
 { Qu& a_ = q[3]; a_.a = a_.a; } if (i.b40.k() != 0) { Qu& a = q[3]; a.f36 = -0.5f; a.f40 = -0.5f / (i.f20 - 1.0f); a.f52 = -0.25f; a.f56 = -0.35f / (i.f20 - 1.0f); a.f64 = -a.f40; a.f60 = a.f56 * -0.3f; a.f44 = 5.0f / i.f12; a.f48 = 0.005f / i.f12; a.f68 = a.f40 * -2.0f / i.f12; a.pr = i.p34; a.e = 1; }
 { Qu& a_ = q[4]; a_.a = a_.a; } if (i.b40.k() != 0) { Qu& a = q[4]; a.f36 = -0.5f; a.f40 = -0.5f / (i.f24 - 1.0f); a.f52 = -0.25f; a.f56 = -0.35f / (i.f24 - 1.0f); a.f64 = -a.f40; a.f60 = a.f56 * -0.3f; a.f44 = 5.0f / i.f12; a.f48 = 0.005f / i.f12; a.f68 = a.f64 / i.f12; a.pr = i.p36; a.e = 1; }
 { Qu& a = q[5]; a.a = i.f4; if (i.b40.k() != 0) { a.f36 = -0.4f; a.f40 = -0.6f / (i.f28 - 1.0f); a.f52 = -0.2f; a.f56 = (-0.6f * 0.7f) / (i.f28 - 1.0f); a.f64 = -a.f40; a.f60 = a.f56 * -0.3f; a.f44 = 5.0f / i.f12; a.f48 = 0.005f / i.f12; a.f68 = a.f64 / i.f12; a.pr = i.p38; a.e = 1; } }
 { Qu& a = q[6]; a = q[5]; a.d = i.f4; a.c = i.f4; }
 for (int a = 0; a < 10; a++) for (int b = 0; b < 10; b++) t[a][b] = 1;
 t[0][0] = 0; t[0][1] = 0; t[0][9] = 3; t[0][2] = 1; t[0][3] = 2; t[0][4] = 4; t[0][5] = 5; t[0][6] = 4; t[0][8] = 6;
 t[1][0] = 0; t[1][1] = 0; t[1][9] = 3; t[1][2] = 1; t[1][3] = 1; t[1][4] = 3; t[1][5] = 3; t[1][6] = 3; t[1][8] = 3;
 t[9][0] = 3; t[9][1] = 3; t[9][9] = 3; t[9][2] = 1; t[9][3] = 1; t[9][4] = 3; t[9][5] = 3; t[9][6] = 3; t[9][8] = 3;
 t[2][0] = 1; t[2][1] = 1; t[2][9] = 1; t[2][2] = 1; t[2][3] = 1; t[2][4] = 1; t[2][5] = 1; t[2][6] = 3; t[2][8] = 1;
 t[3][0] = 2; t[3][1] = 1; t[3][9] = 1; t[3][2] = 1; t[3][3] = 1; t[3][4] = 1; t[3][5] = 1; t[3][6] = 3; t[3][8] = 1;
 t[4][0] = 4; t[4][1] = 3; t[4][9] = 3; t[4][2] = 1; t[4][3] = 1; t[4][4] = 1; t[4][5] = 3; t[4][6] = 3; t[4][8] = 3;
 t[5][0] = 5; t[5][1] = 3; t[5][9] = 3; t[5][2] = 1; t[5][3] = 1; t[5][4] = 3; t[5][5] = 3; t[5][6] = 3; t[5][8] = 3;
 t[6][0] = 4; t[6][1] = 3; t[6][9] = 3; t[6][2] = 3; t[6][3] = 3; t[6][4] = 3; t[6][5] = 3; t[6][6] = 3; t[6][8] = 3;
 t[8][0] = 6; t[8][1] = 3; t[8][9] = 3; t[8][2] = 1; t[8][3] = 1; t[8][4] = 3; t[8][5] = 3; t[8][6] = 3; t[8][8] = 3;
}
int z1[sizeof(Qu) == 80 ? 1 : -1], z2[__builtin_offsetof(Di, q) == 6944 ? 1 : -1];
// as .xg 00d780b8
