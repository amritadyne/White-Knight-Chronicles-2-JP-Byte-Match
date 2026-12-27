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
struct Record {
    u32 args[8];
    u32 b[8];
    int z[2];
};

struct Manager {
    char pad_1[16];
    Record* recs;
};

struct G_ {
    Manager* m;
    char pad_2[20];
    int cur;
    u32 k;
};

extern G_ GG;
extern Manager* g_0046e8f8_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) u32 stub_0046d4a0(Manager* m, u32 x) {
    asm("");
    return (u32)1;
}
static __attribute__((noinline)) u32 stub_0046d564(Manager* m, u32 x) {
    asm("");
    return (u32)1;
}
int fn_0046e8f8(Value* args, int argc) {
    if (GG.k > 7) {
        return 0;
    }
    u32 id = fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0);
    u32 v = stub_0046d4a0(GG.m, id);
    Record* r = &GG.m->recs[GG.cur];
    r->args[GG.k] = v;
    if (argc == 2) {
        id = fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0);
        v = stub_0046d564(GG.m, id);
        r->b[GG.k] = v;
    }
    GG.k++;
    return 1;
}
}
