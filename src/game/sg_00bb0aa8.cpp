#include "wkc2.h"

extern "C" {
void fn_00b97664(int);
void fn_00b975e8(int);
void fn_00bada68(void*) throw();
void fn_00bb6af4(void*) throw();
}
struct _Lockit_00bb0aa8 {
    _Lockit_00bb0aa8(int k) { fn_00b97664(k); }
    ~_Lockit_00bb0aa8() { fn_00b975e8(0); }
};
struct facet_00bb0aa8 {
    virtual ~facet_00bb0aa8();
    unsigned int _Refs;
    facet_00bb0aa8* _Decref() {
        _Lockit_00bb0aa8 _Lock(0);
        if (0 < _Refs && _Refs < (unsigned int)(-1)) --_Refs;
        return _Refs == 0 ? this : 0;
    }
};
struct _Locimp_00bb0aa8 : facet_00bb0aa8 { char pad[64]; };
struct locale_00bb0aa8 {
    _Locimp_00bb0aa8* _Ptr;
    ~locale_00bb0aa8() throw() { if (_Ptr != 0) delete _Ptr->_Decref(); }
    static void operator delete(void* p) { fn_00bada68(p); }
};
struct Node_00bb0aa8 { Node_00bb0aa8* n; facet_00bb0aa8* p; Node_00bb0aa8(Node_00bb0aa8* a, facet_00bb0aa8* b) : n(a), p(b) {} ~Node_00bb0aa8()  { delete p->_Decref(); } static void operator delete(void* p) { fn_00bada68(p); } static void* operator new(__SIZE_TYPE__ n) throw() __asm__("fn_00bb3234"); };
extern Node_00bb0aa8* g_01552cc0_; extern "C" int fn_00b900b0(void (*)()) ; extern "C" void fn_00bb0c8c();
extern "C" void fn_00bb0aa8(facet_00bb0aa8* p) { if (g_01552cc0_ == 0) fn_00b900b0(&fn_00bb0c8c); g_01552cc0_ = new Node_00bb0aa8(g_01552cc0_, p); }
// as .fn_00bb0aa8 00bb0aa8
