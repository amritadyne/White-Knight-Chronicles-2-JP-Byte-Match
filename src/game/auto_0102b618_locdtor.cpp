#include "wkc2.h"

extern "C" {
void fn_00b97664(int);
void fn_00b975e8(int);
}
struct _Lockit {
    _Lockit(int k) { fn_00b97664(k); }
    ~_Lockit() { fn_00b975e8(0); }
};
struct facet {
    virtual ~facet();
    unsigned int _Refs;
    facet* _Decref() {
        _Lockit _Lock(0);
        if (0 < _Refs && _Refs < (unsigned int)(-1)) --_Refs;
        return _Refs == 0 ? this : 0;
    }
};
struct _Locimp : facet { char pad[64]; };
struct holder { _Locimp* _Ptr; };
extern "C" {
void fn_0102b6a4(holder* h) throw() {
    if (h->_Ptr != 0)
        delete h->_Ptr->_Decref();
}
}
