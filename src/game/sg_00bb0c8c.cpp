#include "wkc2.h"

extern "C" {
void fn_00b97664(int);
void fn_00b975e8(int);
void fn_00bada68(void*) throw();
void fn_00bb6af4(void*) throw();
}
struct _Lockit_00bb0c8c {
    _Lockit_00bb0c8c(int k) { fn_00b97664(k); }
    ~_Lockit_00bb0c8c() { fn_00b975e8(0); }
};
struct facet_00bb0c8c {
    virtual ~facet_00bb0c8c();
    unsigned int _Refs;
    facet_00bb0c8c* _Decref() {
        _Lockit_00bb0c8c _Lock(0);
        if (0 < _Refs && _Refs < (unsigned int)(-1)) --_Refs;
        return _Refs == 0 ? this : 0;
    }
};
struct _Locimp_00bb0c8c : facet_00bb0c8c { char pad[64]; };
struct locale_00bb0c8c {
    _Locimp_00bb0c8c* _Ptr;
    ~locale_00bb0c8c() throw() { if (_Ptr != 0) delete _Ptr->_Decref(); }
    static void operator delete(void* p) { fn_00bada68(p); }
};
struct Node_00bb0c8c { Node_00bb0c8c* n; facet_00bb0c8c* p; Node_00bb0c8c(Node_00bb0c8c* a, facet_00bb0c8c* b) : n(a), p(b) {} ~Node_00bb0c8c()  { delete p->_Decref(); } static void operator delete(void* p) { fn_00bada68(p); } static void* operator new(__SIZE_TYPE__ n)  __asm__("fn_00b900b0"); };
extern Node_00bb0c8c* g_01552cc0_; extern "C" int fn_00bb3234(void (*)()) ; extern "C" void fn_00bb0c8c();
extern "C" void fn_00bb0c8c() { _Lockit_00bb0c8c k(0); while (g_01552cc0_) { Node_00bb0c8c* n = g_01552cc0_; g_01552cc0_ = n->n; delete n; } }
// as .fn_00bb0c8c 00bb0c8c
