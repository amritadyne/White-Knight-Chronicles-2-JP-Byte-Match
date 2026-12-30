#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); };
extern Er* g_01558b94;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } hkBool() {} void operator=(const hkBool& o) { v = o.v; } };
struct RO { virtual ~RO(); u16 ms, rc; void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 44); c->ms = n; return c; } void rm() __asm__("fn_00c922e8"); };
struct Vv { V4 q; Vv() {} void operator=(const Vv& o) { const V4 z = o.q; q = z; } };
struct Xf { Vv r[4]; void operator=(const Xf& o) { r[0] = o.r[0]; r[1] = o.r[1]; r[2] = o.r[2]; r[3] = o.r[3]; } };
struct M3 { Vv r[3]; void operator=(const M3& o) { r[0] = o.r[0]; r[1] = o.r[1]; r[2] = o.r[2]; } };
struct A_ { u16 ty; };
struct Tr : A_ { Xf a __attribute__((aligned(16))); Xf b; };
struct Mo : A_ { u8 en, ax; s16 o1, o2; float t; void* m; };
struct Mo2 { Mo m; int x; };
struct Fr : A_ { u8 en, ax, nu; float f; };
struct Li : A_ { u8 en, ax; float a, b, c; };
struct L2 : A_ { u8 en, ax, rf; float a, b, c; };
struct An : A_ { u8 ax; };
struct Ba : A_ { u8 b; u8 c; float f; };
struct Rm : A_ { u8 en; s16 o1, o2; M3 t; void* m[3]; };
struct AH { Tr t; Mo2 m; Fr f; Li l; An n; Ba b; };
struct AR { Tr t; Rm m; Fr f; L2 l; L2 c; L2 p; Ba b; };
struct Da : RO { u32 u; virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual int ty() const; };
struct LH : Da { AH a; }; struct RD : Da { AR a; };
struct PH : Da { AH a; PH() __asm__("fn_00e573c0"); void sm(void* m) __asm__("fn_00e57224"); void sa(void* r, hkBool e) __asm__("fn_00e57368"); };
struct PR : Da { AR a; PR() __asm__("fn_00ded964"); void s1(void* m) __asm__("fn_00ded838"); void s2_(void* m) __asm__("fn_00ded89c"); void s3_(void* m) __asm__("fn_00ded900"); void sa(void* r, hkBool e) __asm__("fn_00decd68"); };
enum Pr { P0, P1 = 7 };
struct Ci : RO { Pr gp() const { return (Pr)pr; } u32 u; Da* d; u32 y; void* a; void* b; u8 pr; u8 q[11]; const char* nm; u32 w[3]; Ci(void* a, void* b, Da* d, u8 p) __asm__("fn_00de9d0c"); };
Ci* xg(const Ci* c, void* m, hkBool e) __asm__("xg");
Ci* xg(const Ci* c, void* m, hkBool e) {
 Da* d = c->d; void* a = c->a; void* b = c->b;
 Ci* r; switch (d->ty()) {
 case 2: { PH* p = new PH; LH* s = (LH*)d; p->a = s->a; p->sm(m); p->sa(0, e); const u8 pr = c->pr; r = new Ci(a, b, p, pr); p->rm(); r->nm = c->nm; return r; }
 case 7: { PR* p = new PR; RD* s = (RD*)d; p->a = s->a; p->s1(m); p->s2_(m); p->s3_(m); p->sa(0, e); const u8 pr = c->pr; r = new Ci(a, b, p, pr); p->rm(); r->nm = c->nm; return r; }
 default: { { char bf[512]; Oss os(bf, 512); os << "Cannot convert constraint \"" << c->nm << "\" to a powered constraint."; g_01558b94->ms(1, 0xabba1b34, bf, "Constraint/Bilateral/hkpConstraintUtils.cpp", 87); }
  { char bf[512]; Oss os(bf, 512); os << "Only limited hinges and ragdoll constraints can be powered."; g_01558b94->ms(1, 0xabba1b34, bf, "Constraint/Bilateral/hkpConstraintUtils.cpp", 88); } return 0; } } }
int z1[sizeof(PH) == 224 ? 1 : -1], z2[sizeof(PR) == 320 ? 1 : -1], z3[sizeof(Ci) == 56 ? 1 : -1];
// as .xg 00f02d88
