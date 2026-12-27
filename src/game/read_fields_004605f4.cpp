/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[56];
    u8 a;
    u8 b;
    u8 c;
};

struct Manager {
    int state;
};

extern Manager* g_004605f4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) Record* stub_0045e890(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_004605f4(Value* args) {
    Record* r = stub_0045e890(g_004605f4_0);
    if (!r) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args);
    if (g_004605f4_0->state == 10) {
        r->a = x;
        r->b = y;
        r->c = z;
    }
    return 1;
}
}
