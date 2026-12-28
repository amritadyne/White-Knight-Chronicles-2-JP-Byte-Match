#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" {  void fn_00bc3750(void* p); void fn_000f3500(void* heap, void* p, u32 size); }
struct RefBase_be2ed0 { ~RefBase_be2ed0() {} };
struct RefArr_be2ed0 { void* p; ~RefArr_be2ed0() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RefItem_be2ed0 { int k; RefArr_be2ed0 a; };
static inline void ref_dec(volatile int* n) { --*n; }
static inline void ref_inc(volatile int* n) { ++*n; }
static inline int ref_get(volatile int* n) { return *n; }
template <int N> struct RefBlock_be2ed0 : RefBase_be2ed0 {
    int n;
    RefItem_be2ed0 e[N];
    ~RefBlock_be2ed0() {}
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { ref_dec(&n); return ref_get(&n); }
    void rel() { if (release() == 0) delete this; }
    void addref() { ref_inc(&n); ref_get(&n); }
};
template <int N> struct Ref_be2ed0 {
    RefBlock_be2ed0<N>* p;
    void free() { if (p) { p->rel(); p = 0; } }
    Ref_be2ed0() { p = 0; }
    Ref_be2ed0(const Ref_be2ed0& o) { p = o.p; if (p) p->addref(); }
    ~Ref_be2ed0() { free(); }
    Ref_be2ed0& operator=(const Ref_be2ed0& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};
struct Val_be2ed0 { int k; Ref_be2ed0<2> r;  };
struct Node_be2ed0 { Node_be2ed0* l; Node_be2ed0* p; Node_be2ed0* r; Val_be2ed0 v; char c, nil; };
struct Tree_be2ed0 { void dealloc(Node_be2ed0* n) { fn_000f3500((void*)3, n, sizeof(Node_be2ed0)); } 
 void erase(Node_be2ed0* p); };
inline void Tree_be2ed0::erase(Node_be2ed0* p) { for (Node_be2ed0* n = p; !n->nil; p = n) { erase(n->r); n = n->l; p->v.~Val_be2ed0(); dealloc(p); } }
extern "C" void stub_00be2ed0(Tree_be2ed0* t, Node_be2ed0* n) { t->erase(n); }
