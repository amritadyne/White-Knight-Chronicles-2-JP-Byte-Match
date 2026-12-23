/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0037a3c4(void*, int);
struct Record {
    char pad_1[18];
    u8 a;
    u8 b;
    char pad_2[84];
};

struct Manager {
    char pad_3[28];
    void* heap;
    Record* recs;
    char pad_4[4];
    int cur;
};

extern Manager* g_004387f4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00436534(Manager* m, int k) {
    asm("");
    return (bool)1;
}
int fn_004387f4(Value* args, int argc) {
    if (!stub_00436534(g_004387f4_0, -1)) {
        return 0;
    }
    if (!fn_0037a3c4(g_004387f4_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_004387f4_0->recs[g_004387f4_0->cur];
    int x = fn_00041b4c(args);
    int y = argc > 1 ? fn_00041b4c(args + 1) : 0;
    r->a = x;
    r->b = y;
    return 1;
}
}
