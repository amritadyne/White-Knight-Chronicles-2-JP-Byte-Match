#include "wkc2.h"

extern "C" {
void fn_00b97664(int);
void fn_00b975e8(int);
void fn_00bada68(void*) throw();
void fn_00bb6af4(void*) throw();
}
struct _Lockit_00bb0db8 {
    _Lockit_00bb0db8(int k) { fn_00b97664(k); }
    ~_Lockit_00bb0db8() { fn_00b975e8(0); }
};
struct facet_00bb0db8 {
    virtual ~facet_00bb0db8();
    unsigned int _Refs;
    facet_00bb0db8* _Decref() {
        _Lockit_00bb0db8 _Lock(0);
        if (0 < _Refs && _Refs < (unsigned int)(-1)) --_Refs;
        return _Refs == 0 ? this : 0;
    }
};
struct _Locimp_00bb0db8 : facet_00bb0db8 { char pad[64]; };
struct locale_00bb0db8 {
    _Locimp_00bb0db8* _Ptr;
    ~locale_00bb0db8() throw() { if (_Ptr != 0) delete _Ptr->_Decref(); }
    static void operator delete(void* p) { fn_00bada68(p); }
};
struct Node_00bb0db8 { Node_00bb0db8* n; facet_00bb0db8* p; };
struct id_00bb0db8 { u32 v; id_00bb0db8(u32 x = 0) : v(x) {} }; struct Al_00bb0db8 { Node_00bb0db8* h; u32 z; id_00bb0db8 a, b; locale_00bb0db8 l; } g_01552cc0;
// as ._Z41__static_initialization_and_destruction_0ii 00bb0db8
// as ._GLOBAL__D_g_01552cc0 00bb0ee0
// as ._GLOBAL__I_g_01552cc0 00bb0ef0
