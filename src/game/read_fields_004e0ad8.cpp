/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int a;
    char* b;
};

struct Obj {
    char pad_1[88];
    Record* list;
    int count;
    u32 cur;
};

struct Manager {
    int z;
};

struct G_ {
    char pad_2[12];
    Obj* o;
};

extern G_ GG;
extern Manager* g_004e0ad8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004e0ad8(Value* args) {
    if (!GG.o->list && GG.o->cur < GG.o->count) {
        return 0;
    }
    Record* r = &GG.o->list[GG.o->cur++];
    r->a = fn_00041b4c(args++);
    r->b = fn_00041bd0(args);
    return 1;
}
}
