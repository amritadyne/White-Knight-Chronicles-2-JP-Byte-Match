/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" {
struct Ob* fn_0040b90c(void*);
void* fn_00bc2f10(void*, const void*, u32);
}
struct Sub {
    char pad_1[184];
    char s1[128];
    char s2[64];
    u16 k;
};

struct Ob {
    char pad_2[128];
    Sub size;
};

struct S3 {
    char pad_3[260];
    void* q;
};

struct S2 {
    char pad_4[8];
    S3* q;
};

struct S1 {
    char pad_5[108];
    S2* q;
};

struct G_ {
    S1* q;
};

extern G_ GG;
struct Manager {
    char pad_6[8];
    bool on;
};

extern Manager* g_004968c8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004968c8(Value* args) {
    if (!g_004968c8_0->on) {
        return 1;
    }
    char* size = fn_00041bd0(args++);
    char* t = fn_00041bd0(args++);
    int k = fn_00041b4c(args);
    Ob* b = fn_0040b90c(GG.q->q->q->q);
    if (!b) {
        return 0;
    }
    Sub* o = &b->size;
    o->s1[0] = 0;
    o->s2[0] = 0;
    if (size) {
        fn_00bc2f10(o->s1, size, 127);
        o->s1[127] = 0;
    }
    if (t) {
        fn_00bc2f10(o->s2, t, 63);
        o->s2[63] = 0;
    }
    o->k = k;
    return 1;
}
}
