#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Tm { u64 a, b, c, d, e; void clr() { a = 0; b = 0; c = 0; d = 0; e = 0; } };
struct Op { u32 v[2]; Tm t;  u32 a48; u32 z1[2];  u32 a60; char b[88];  volatile u32 a152; s8 z2;  void* a160; u8 z3;  u64 a168; s64 a176; u64 a184;  u32 a192; u8 z4;  s64 a200;  u32 a208; void* a212; void* a216; };
extern "C" void fn_00bc80a0(void*, int, u32);
void f(Op* x) { x->t.clr(); __lwsync(); x->a48 = 0; x->a60 = 0; fn_00bc80a0(x->b, 0, 88); __lwsync(); x->a152 = 0; x->a160 = 0; x->a168 = 0; x->a176 = 0; x->a184 = 0; x->a192 = 0; x->a200 = 0; x->a208 = 0; x->a212 = 0; x->a216 = 0; }