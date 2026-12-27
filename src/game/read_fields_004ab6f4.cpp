/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Manager;
struct Record {
    char pad_1[32];
    int v[4];
};

extern Manager* g_004ab6f4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_004aaec8(Manager* m) {
    asm("");
    return (bool)1;
}
static __attribute__((noinline, pure)) Record* stub_004ab0e0(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_004ab6f4(Value* args, int argc) {
    if (!stub_004aaec8(g_004ab6f4_0)) {
        return 0;
    }
    Record* r = stub_004ab0e0(g_004ab6f4_0);
    if (!r) {
        return 0;
    }
    for (int i = 0; i < argc; i++) {
        if (i >= 4) {
            return 1;
        }
        r->v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
