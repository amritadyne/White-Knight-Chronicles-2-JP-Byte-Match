/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[8];
    int v[6];
};

struct Manager {
    char pad_2[88];
    Record* recs;
    char pad_3[4];
    int cur;
};

extern Manager* g_004ad7e4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_004aaec8(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_004ad7e4(Value* args, int argc) {
    if (!stub_004aaec8(g_004ad7e4_0)) {
        return 0;
    }
    Record* r = &g_004ad7e4_0->recs[g_004ad7e4_0->cur];
    for (int i = 0; i < argc; i++) {
        r->v[(u8)i] = fn_00041b4c(args++);
    }
    return 1;
}
}
