/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C"

    extern "C" float
    fn_00041b94(Value*);
struct Set {
    char pad_1[28];
    int base;
};

struct Record {
    char pad_2[8];
    float w;
    char pad_3[4];
    float d, x, y, z;
};

struct D_ {
    u64 f;
};

struct T_;
struct Manager;
extern Manager* g_001a30ac_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) Set* stub_0019fd0c(T_* t) {
    asm("");
    return (Set*)1;
}
static __attribute__((noinline, pure)) D_* stub_0019fd14(T_* t) {
    asm("");
    return (D_*)1;
}
static __attribute__((noinline)) Record* stub_001a2d1c(T_* t, int x, int y, float z) {
    Record* r;
    __asm__ volatile("" : "=r"(r) : "r"(t), "r"(x), "r"(y), "f"(z));
    return r;
}
int fn_001a30ac(Value* args, int count, T_* t) {
    Set* size = stub_0019fd0c(t);
    if ((u32)(stub_0019fd14(t)->f >> 63)) {
        return 0;
    }
    int x = fn_00041b4c(args++) + size->base;
    int y = fn_00041b4c(args++) + size->base;
    float z = fn_00041b94(args++);
    Record* r = stub_001a2d1c(t, x, y, z);
    if (!r) {
        return 0;
    }
    float v = fn_00041b94(args++);
    float k = r->x;
    r->x = v * k;
    r->y = k * fn_00041b94(args++);
    r->z = k * fn_00041b94(args++);
    if (count > 6) {
        r->d = fn_00041b94(args++);
    }
    r->w = 0.5f;
    if (count > 7) {
        float w = fn_00041b94(args++);
        r->w = w;
        if (w > 1.0f or w < 0.0f) {
            r->w = 0.5f;
        }
    }
    return 1;
}
}
