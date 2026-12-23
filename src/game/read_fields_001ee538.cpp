/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" u32 fn_000769b4(void*, char*, int, int, int, int);
struct Obj_ {
    int x;
};

extern Obj_ H_;

extern "C" float fn_00041b94(Value*);
struct It {
    u16 k, v;
    u32 id;
    int z;
};

struct Obj {
    char pad_1[12];
    u8 c;
    char pad_2[49];
    u8 count;
    char pad_3[17];
    int on;
    char pad_4[2112];
    It v[48];
    char pad_5[5156];
    u8 on2;
};

struct Manager {
    char pad_6[64];
    Obj* o;
};

extern "C" u8 fn_00076ee8(void*, u32);
struct G2_ {
    char pad_7[76];
    int t;
    u8 get(u32 id) {
        return fn_00076ee8(&t, id);
    }
};

G2_ G2;
extern Manager* g_001ee538_0;

extern "C" {
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
void* fn_00031c3c(void*, u32, int, int);
}
static inline void* get(void* heap_ptr, u32 size) {
    if (size == 0) {
        return 0;
    }
    return fn_00031c3c(heap_ptr, size, 16, 0);
}

extern "C" {
int fn_001ee538(Value* args, int argc) {
    Obj* o = g_001ee538_0->o;
    if (!o) {
        return 1;
    }
    if (!o->on and !o->on2) {
        return 1;
    }
    if (!o->c) {
        return 1;
    }
    if (o->count >= 48) {
        return 1;
    }
    It* p = &o->v[o->count];
    p->k = 15;
    p->id = G2.get(fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0));
    p->v = 0;
    if (argc > 1) {
        p->v = fn_00041b94(args) * 65535.0f;
    }
    o->count++;
    return 0;
}
}
