#include "wkc2.h"

extern "C" {
void fn_00b97664(int);
void fn_00b975e8(int);
void fn_00bada68(void*) throw();
void fn_00bb6af4(void*) throw();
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
struct locale {
    _Locimp* _Ptr;
    ~locale() throw() { if (_Ptr != 0) delete _Ptr->_Decref(); }
    static void operator delete(void* p) { fn_00bada68(p); }
};
struct _Mutex {
    char pad[52];
    ~_Mutex() { fn_00bb6af4(this); }
};
struct unk_01027a7c_a0 {
    _Mutex _Mylock;
    locale* _Plocale;
    virtual ~unk_01027a7c_a0() throw();
    static void operator delete(void* p) { fn_00bada68(p); }
};
unk_01027a7c_a0::~unk_01027a7c_a0() throw() {
    delete _Plocale;
}
