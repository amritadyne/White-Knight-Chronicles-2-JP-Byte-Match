// The value a hashed name gives a character's field: 0 when the field is
// switched off, or when the name is another one's.
#include "wkc2.h"

extern "C" {

float fn_005a2b20(float);

static __attribute__((noinline)) int stub_0059a0f4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct rec_0059bee8 {
    u8 on;
    char pad_1[23];
    short value;
};

float fn_0059bee8(rec_0059bee8** a0) {
    rec_0059bee8* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0x5b1a5863) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_0059bf70 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_0059bf70(rec_0059bf70** a0) {
    rec_0059bf70* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0xfc973c97) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_0059bff8 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_0059bff8(rec_0059bff8** a0) {
    rec_0059bff8* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0x15f499a2) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_0059cbf8 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_0059cbf8(rec_0059cbf8** a0) {
    rec_0059cbf8* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0xc114095f) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_0059cd44 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_0059cd44(rec_0059cd44** a0) {
    rec_0059cd44* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0x90236ac0) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_0059fa68 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_0059fa68(rec_0059fa68** a0) {
    rec_0059fa68* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0x2ad6aa1e) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_0059fbf4 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_0059fbf4(rec_0059fbf4** a0) {
    rec_0059fbf4* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0x3c57adb2) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_005a03ac {
    u8 on;
    char pad_1[23];
    short value;
};

float fn_005a03ac(rec_005a03ac** a0) {
    rec_005a03ac* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0x69cb82cc) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_005a0434 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_005a0434(rec_005a0434** a0) {
    rec_005a0434* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0x69cb82cc) return 0.0f;
    return fn_005a2b20(p->value);
}

struct rec_005a0a50 {
    u8 on;
    char pad_1[21];
    short value;
};

float fn_005a0a50(rec_005a0a50** a0) {
    rec_005a0a50* p = *a0;
    if (p->on != 0) return 0.0f;
    if (stub_0059a0f4(a0) != (int)0xb19945fd) return 0.0f;
    return fn_005a2b20(p->value);
}

}
