extern u32 VT[] __asm__("lbl_01366088");
struct H { char z[15]; u8 f; u8 z1; u32 s, o; };
struct C { s8 c; C() : c(0) {} };
struct T { int vt; char* p; u32 s; s8 f; u32 z[13]; C b[64]; T(H* const* q); };
extern "C" void fn_00c5f45c(u32*, const u32*);
extern "C" { static __attribute__((noinline)) void fn_00ae4638(T* a0) { T* a0_29 = a0; __asm__ volatile("" : : "r"(a0) : "memory"); stub_any(); } }
static inline void init(T* t, char* p, s8 s, u8 f) { t->s = s; t->p = p; fn_00ae4638(t); u8 q355 = t->f; q355 = f; }
static inline void sw(volatile u32* r, const u32* p) { fn_00c5f45c((u32*)r, p); }
T::T(H* const* q) : vt((u32)VT) { H* h = *q;  volatile u32 a, b_; if ((h->f == 0)) { a = h->o; b_ = h->s; init(this, (char*)h + a, b_, false); } else { sw(&a, &h->o); sw(&b_, &h->s); init(this, (char*)h + a, b_, true); } }
// as ._ZN1TC1EPKP1H 0
