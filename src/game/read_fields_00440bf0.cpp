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
    char pad_1[16];
    Record* recs;
    u32 count;
    u32 cur;
};

struct Manager {
    int z;
};

struct G_ {
    int z;
    Obj* o;
};

extern G_ GG;
extern Manager* g_00440bf0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) bool stub_0043ffbc(Obj* o) {
    asm("");
    return (bool)1;
}
int fn_00440bf0(Value* args) {
    Obj* o = GG.o;
    if (!stub_0043ffbc(o)) {
        return 0;
    }
    if (o->count <= o->cur) {
        return 0;
    }
    Record* r = &o->recs[o->cur];
    r->a = fn_00041b4c(&args[0]);
    r->b = fn_00041bd0(&args[2]);
    GG.o->cur++;
    return 1;
}
}
