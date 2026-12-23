#ifndef WKC2_REF_H
#define WKC2_REF_H
/* Resource classes the game's destructors and setters inline: a
   reference-counted block of N owned pointers and its handle (Ref), a
   handle of an engine object (Res) and an owned pointer (Own). The empty
   base destructor gives each function its empty landing pad, and
   "int release()" the order of the loop's compare. */
#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" {
void fn_00bc3750(void* p);
void fn_00bc37a0(void* p);
void fn_00bc3740(void* p);
void fn_000f3500(void* heap, void* p, u32 size);
}
struct RefBase { ~RefBase() {} };
struct RefArr { void* p; ~RefArr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RefItem { int k; RefArr a; };
static inline void ref_dec(volatile int* n) { --*n; }
static inline void ref_inc(volatile int* n) { ++*n; }
static inline int ref_get(volatile int* n) { return *n; }
template <int N> struct RefBlock : RefBase {
    int n;
    RefItem e[N];
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { ref_dec(&n); return ref_get(&n); }
    void addref() { ref_inc(&n); ref_get(&n); }
};
template <int N> struct Ref {
    RefBlock<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; p = 0; } }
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
#endif
