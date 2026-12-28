// flags: -O2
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
struct St2 { s8 z[40]; s8 m_40; }; struct St5 { u32 z[10]; s8 m_40; }; extern s8 g3[] __asm__("g_01552a28"); extern "C" void fn_00badbb0(void*); struct St_00badf98 { s8 z[40]; s8 m_40[8]; }; extern St_00badf98 g_01552a28_;
struct ios_base_00badf98 { int _Stdstr; u32 z[7]; locale* _Ploc; void tidy() { fn_00badbb0(this); } static void cl(ios_base_00badf98* p) { if (p->_Stdstr && 0 < --g_01552a28_.m_40[p->_Stdstr]) return; fn_00badbb0(p); delete p->_Ploc; } virtual ~ios_base_00badf98(); static void operator delete(void* p) { fn_00bada68(p); } };
ios_base_00badf98::~ios_base_00badf98() { if (_Stdstr && 0 < --((St2*)((s8*)&g_01552a28_ + _Stdstr))->m_40) return; fn_00badbb0(this); delete _Ploc; }
