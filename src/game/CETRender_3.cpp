// Destructors of a CETRender class (fn_00c4e528 base, fn_00c4e5ac deleting).
// The member array of 512 records is destroyed in reverse, then the base.
#include "wkc2.h"

// Callees defined in the same file in the original (called without a TOC
// restore); stand-ins here, skipped by the checker (names starting with
// stub_, also as a class name).
extern "C" __attribute__((noinline)) int stub_009a87e0(void* p) throw() { asm volatile(""); return 0; }

struct stub_009a87d8_item {
    ~stub_009a87d8_item() throw();
    char pad[160];
};

__attribute__((noinline)) stub_009a87d8_item::~stub_009a87d8_item() throw() { asm volatile(""); }

struct CETRender_3_Base {
    virtual ~CETRender_3_Base() throw();
};

struct CETRender_3 : CETRender_3_Base {
    virtual ~CETRender_3() throw();
    char pad_4[12];
    char f_10[176];
    stub_009a87d8_item items[512];
};

CETRender_3::~CETRender_3() throw() { stub_009a87e0(f_10); }
