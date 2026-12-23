// Constructs a set of ten slots.
#include "wkc2.h"
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }

extern "C" {

void* fn_00bc80a0(void*, int, int);
static void __attribute__((noinline)) stub_009b18e4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_009b2078(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct slot_009b20bc {
    char pad_0[272];
    slot_009b20bc() { stub_009b18e4(this); }
};

struct slot_set_009b20bc {
    slot_009b20bc slots[10];
    char pad_aa0[8];
    float f_aa8;

    slot_set_009b20bc() {
        fn_00bc80a0(this, -1, 2732);
        f_aa8 = 0;
    }
};

void fn_009b20bc(slot_set_009b20bc* s) {
    new (s) slot_set_009b20bc;
    stub_009b2078(s);
}

struct slot_009b25ec {
    char pad_0[272];
    slot_009b25ec() { stub_009b18e4(this); }
};

struct slot_set_009b25ec {
    slot_009b25ec slots[10];
    char pad_aa0[8];
    float f_aa8;

    slot_set_009b25ec() {
        fn_00bc80a0(this, -1, 2732);
        f_aa8 = 0;
    }
};

void fn_009b25ec(slot_set_009b25ec* s) {
    new (s) slot_set_009b25ec;
    stub_009b2078(s);
}

}
