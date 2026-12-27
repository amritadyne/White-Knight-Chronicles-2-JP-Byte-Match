extern "C" { u8 fn_00b895b0(u32); int fn_00b89588(u32); }
extern const u8 tb[] __asm__("lbl_tb");
struct A { u16 a, b, c, d; }; struct B { int x[2];  int h; }; struct O { u16 a, b, c; u8 d, e;  u32 f; };
void f(A* a, B* b, O* o) { o->e = fn_00b895b0(b->h); int k = fn_00b89588(b->h); o->b = 0; o->f = k + a->d; o->d = tb[a->b]; }
