/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" float fn_00041b94(Value*);

extern "C" int fn_00041b4c(Value*);
struct Record {
    char pad_1[44];
    float v;
    char pad_2[8];
};

struct Obj {
    char pad_3[82];
    u16 off;
};

struct T_ {
    Obj* o;
};

struct Manager {
    char pad_4[20];
    int cur;
    char pad_5[20];
    T_* t;
    char pad_6[28];
    int st;
};

static inline Record* recs(Obj* o) {
    return (Record*)((char*)o + o->off);
}
static inline float num(Value* args) {
    if (args->type == 2) {
        return fn_00041b94(args);
    }
    return fn_00041b4c(args);
}
extern Manager* g_00230f78_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
int fn_00230f78(Value* args, int argc) {
    if (argc != 1) {
        return 1;
    }
    if (g_00230f78_0->st >= 0) {
        return 1;
    }
    recs(g_00230f78_0->t->o)[g_00230f78_0->cur].v = num(args) * 0.01745329238474369f;
    return 0;
}
}
