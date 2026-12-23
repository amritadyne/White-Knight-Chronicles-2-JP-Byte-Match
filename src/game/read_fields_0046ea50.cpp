/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_000769b4(void*, char*, int, int, int, int);
struct Obj_ {
    int x;
};

extern Obj_ H_;
union Any {
    int i;
    char c[4];
};

struct Record {
    int v[4];
};

struct Manager {
    char pad_1[12];
    Record* recs;
};

struct G_ {
    Manager* m;
    char pad_2[12];
    int cur;
    u32 k;
};

extern G_ GG;
extern Manager* g_0046ea50_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) void stub_0046d564(Manager* m, int id) {
    asm("");
}
int fn_0046ea50(Value* args) {
    if (GG.k > 1) {
        return 0;
    }
    int id = fn_000769b4(&H_, fn_00041bd0(args), 0, -1, 0, 0);
    stub_0046d564(GG.m, id);
    *(int*)&GG.m->recs[GG.cur].v[GG.k++] = id;
    return 1;
}
}
