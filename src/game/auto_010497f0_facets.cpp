#include "wkc2.h"

void operator delete[](void*) throw() __asm__("fn_00bada44");
struct _Facet_base {
    virtual ~_Facet_base() {}
    virtual void _Incref() = 0;
    virtual void _Decref_base();  // out of line elsewhere: keeps the vtable out of this file
};
struct facet : _Facet_base {
    virtual ~facet() {}
    virtual void _Incref();       // out of line elsewhere: keeps the vtable out of this file
    unsigned int _Refs;
};
struct unk_01049b0c_a0 : facet {
    char* _Grouping;
    char* _Decimalpoint;
    void _Tidy() { delete[] _Grouping; delete[] _Decimalpoint; }
    virtual ~unk_01049b0c_a0();
};
unk_01049b0c_a0::~unk_01049b0c_a0() {
    _Tidy();
}

struct unk_0104a67c_a0 : facet {
    char* _Grouping;
    char _Decimalpoint;
    char _Kseparator;
    const char* _Falsename;
    const char* _Truename;
    const char* _Extra;
    void _Tidy() { delete[] _Grouping; delete[] (char*)_Falsename; delete[] (char*)_Truename; delete[] (char*)_Extra; }
    virtual ~unk_0104a67c_a0();
};
unk_0104a67c_a0::~unk_0104a67c_a0() {
    _Tidy();
}
