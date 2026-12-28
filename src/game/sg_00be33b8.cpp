#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" {  void fn_00bc3750(void* p); void fn_000f3500(void* heap, void* p, u32 size); }
struct RefBase_be33b8 { ~RefBase_be33b8() {} };
struct RefArr_be33b8 { void* p; ~RefArr_be33b8() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RefItem_be33b8 { int k; RefArr_be33b8 a; };
static inline void ref_dec(volatile int* n) { --*n; }
static inline void ref_inc(volatile int* n) { ++*n; }
static inline int ref_get(volatile int* n) { return *n; }
template <int N> struct RefBlock_be33b8 : RefBase_be33b8 {
    int n;
    RefItem_be33b8 e[N];
    ~RefBlock_be33b8() {}
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { ref_dec(&n); return ref_get(&n); }
    void rel() { if (release() == 0) delete this; }
    void addref() { ref_inc(&n); ref_get(&n); }
};
template <int N> struct Ref_be33b8 {
    RefBlock_be33b8<N>* p;
    void free() { if (p) { p->rel(); p = 0; } }
    Ref_be33b8() { p = 0; }
    Ref_be33b8(const Ref_be33b8& o) { p = o.p; if (p) p->addref(); }
    ~Ref_be33b8() { free(); }
    Ref_be33b8& operator=(const Ref_be33b8& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};
struct Val_be33b8 { int k; Ref_be33b8<1> r;  };
struct Node_be33b8 { Node_be33b8* l; Node_be33b8* p; Node_be33b8* r; Val_be33b8 v; char c, nil; };
struct Tree_be33b8 { void dealloc(Node_be33b8* n) { fn_000f3500((void*)3, n, sizeof(Node_be33b8)); } 
 void erase(Node_be33b8* p); };
inline void Tree_be33b8::erase(Node_be33b8* p) { for (Node_be33b8* n = p; !n->nil; p = n) { erase(n->r); n = n->l; p->v.~Val_be33b8(); dealloc(p); } }
extern "C" void stub_00be33b8(Tree_be33b8* t, Node_be33b8* n) { t->erase(n); }
