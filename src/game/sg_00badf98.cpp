#include "wkc2.h"

extern "C" {
void fn_00b97664(int);
void fn_00b975e8(int);
void fn_00bada68(void*) throw();
void fn_00bb6af4(void*) throw();
}
struct _Lockit_00badf98 {
    _Lockit_00badf98(int k) { fn_00b97664(k); }
    ~_Lockit_00badf98() { fn_00b975e8(0); }
};
struct facet_00badf98 {
    virtual ~facet_00badf98();
    unsigned int _Refs;
    facet_00badf98* _Decref() {
        _Lockit_00badf98 _Lock(0);
        if (0 < _Refs && _Refs < (unsigned int)(-1)) --_Refs;
        return _Refs == 0 ? this : 0;
    }
};
struct _Locimp_00badf98 : facet_00badf98 { char pad[64]; };
struct locale_00badf98 {
    _Locimp_00badf98* _Ptr;
    ~locale_00badf98() throw() { if (_Ptr != 0) delete _Ptr->_Decref(); }
    static void operator delete(void* p) { fn_00bada68(p); }
};
extern "C" { static void __attribute__((noinline)) stub_00badbb0(void*) { __asm__ volatile ("" : : : "memory"); } }static void* stdstr[10]; static s8 stdopens[10];
struct ios_base_00badf98_00badf98 { int _Stdstr; u32 z[7]; locale_00badf98* _Ploc; void tidy() { stub_00badbb0(this); } static void cl(ios_base_00badf98_00badf98* p) { if (p->_Stdstr && 0 < --stdopens[p->_Stdstr]) return; stub_00badbb0(p); delete p->_Ploc; } virtual ~ios_base_00badf98_00badf98(); static void operator delete(void* p) { fn_00bada68(p); } };
ios_base_00badf98_00badf98::~ios_base_00badf98_00badf98() { if (_Stdstr && 0 < --stdopens[_Stdstr]) return; stub_00badbb0(this); delete _Ploc; }
extern "C" int stub_use_00badf98(void* p) { for (int i = 0; i < 10; i++) if (stdstr[i] == p || stdstr[i] == 0) { stdstr[i] = p; ++stdopens[i]; return i; } return 0; }
// as ._ZN26ios_base_00badf98_00badf98D0Ev 00badf98
// as ._ZN26ios_base_00badf98_00badf98D2Ev 00bae268
// as ._ZN26ios_base_00badf98_00badf98D1Ev 00bae118
