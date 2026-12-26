#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_000cd5a0(void*) { stub_any(); }
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" {
void fn_00bc3750(void* p);
void fn_00bc37a0(void* p);
void fn_00bc3740(void* p);
void fn_000f3500(void* heap, void* p, u32 size);
}
struct RefBase { ~RefBase() {} }; 
struct RefArr { void* p; ~RefArr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RefItem { int k; RefArr a;  };
static inline void ref_dec(volatile int* n) { --*n; }
static inline void ref_inc(volatile int* n) { ++*n; }
static inline int ref_get(volatile int* n) { return *n; }
template <int N> struct RefBlock : RefBase {
    int n;
    RefItem e[N];
    ~RefBlock() {}
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { ref_dec(&n); return ref_get(&n); }
    void rel() { if (release() == 0) delete this; }
    void addref() { ref_inc(&n); ref_get(&n); }
};
template <int N> struct Ref {
    RefBlock<N>* p;
    void free() { if (p) { p->rel(); p = 0; } }
    Ref() { p = 0; }
    Ref(const Ref& o) { p = o.p; if (p) p->addref(); }
    ~Ref() { free(); }
    Ref& operator=(const Ref& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};
struct Res {
    void* p;
    void free() { if (p) { fn_00bc3740(p); p = 0; } }
    Res() { p = 0; }
    Res(void* q) { p = q; if (p) fn_00bc37a0(p); }
    Res(const Res& o) { p = o.p; if (p) fn_00bc37a0(p); }
    ~Res() { free(); }
    Res& operator=(const Res& o) {
        if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); }
        return *this;
    }
};
struct D_000cf47c { float f0, f4, f8; float f12, f16; char p[132]; Res a, b; char q[16]; Ref<2> c; char z[12]; Ref<2> d; D_000cf47c(); };
D_000cf47c::D_000cf47c() {
f0 = 0;
f4 = 0;
f8 = 0;
f12 = 1;
f16 = 1;
a = Res(); stub_000cd5a0(this); }
