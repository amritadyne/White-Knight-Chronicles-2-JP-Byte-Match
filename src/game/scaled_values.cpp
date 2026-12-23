// Values scaled by a named factor.
#include "wkc2.h"

extern "C" {

float fn_005a2b20(float);
int fn_00bc59b0(int);

static __attribute__((noinline)) int stub_0059a0f4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct rec_0059dd2c {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059dd2c(rec_0059dd2c** a0, short n) {
    rec_0059dd2c* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0xaecb382) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059de28 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059de28(rec_0059de28** a0, short n) {
    rec_0059de28* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0x9a53ae13) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059df24 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059df24(rec_0059df24** a0, short n) {
    rec_0059df24* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0xed549e85) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059e020 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059e020(rec_0059e020** a0, short n) {
    rec_0059e020* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0x745dcf3f) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059e4c4 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059e4c4(rec_0059e4c4** a0, short n) {
    rec_0059e4c4* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0x98717c8f) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059e5c0 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059e5c0(rec_0059e5c0** a0, short n) {
    rec_0059e5c0* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0xef764c19) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059e6bc {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059e6bc(rec_0059e6bc** a0, short n) {
    rec_0059e6bc* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0x767f1da3) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059e7b8 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059e7b8(rec_0059e7b8** a0, short n) {
    rec_0059e7b8* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0x1782d35) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059e8b4 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059e8b4(rec_0059e8b4** a0, short n) {
    rec_0059e8b4* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0x9d3e6a0a) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059e9b0 {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059e9b0(rec_0059e9b0** a0, short n) {
    rec_0059e9b0* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0xea395a9c) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

struct rec_0059eaac {
    u8 on;
    char pad_1[21];
    short base;
    short factor;
};

short fn_0059eaac(rec_0059eaac** a0, short n) {
    rec_0059eaac* p = *a0;
    if (p->on != 0) return 0;
    if (stub_0059a0f4(a0) != (int)0x73300b26) return 0;
    return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor);
}

}
