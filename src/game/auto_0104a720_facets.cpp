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
struct np4_0104ae08 : facet {
    char* _Grouping;
    char _Decimalpoint;
    char _Kseparator;
    const char* _Falsename;
    const char* _Truename;
    const char* _Extra;
    void _Tidy() { delete[] _Grouping; delete[] (char*)_Falsename; delete[] (char*)_Truename; delete[] (char*)_Extra; }
    virtual ~np4_0104ae08() { _Tidy(); }
    virtual void _Key();
};
struct unk_0104ae08_a0 : np4_0104ae08 {
    virtual ~unk_0104ae08_a0();
};
unk_0104ae08_a0::~unk_0104ae08_a0() {}

struct np4_0104be00 : facet {
    char* _Grouping;
    char _Decimalpoint;
    char _Kseparator;
    const char* _Falsename;
    const char* _Truename;
    const char* _Extra;
    void _Tidy() { delete[] _Grouping; delete[] (char*)_Falsename; delete[] (char*)_Truename; delete[] (char*)_Extra; }
    virtual ~np4_0104be00() { _Tidy(); }
    virtual void _Key();
};
struct unk_0104be00_a0 : np4_0104be00 {
    virtual ~unk_0104be00_a0();
};
unk_0104be00_a0::~unk_0104be00_a0() {}
