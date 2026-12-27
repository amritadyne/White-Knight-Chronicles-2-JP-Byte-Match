/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[20];
    int a;
    u16 b;
    char pad_2[10];
    u16 c;
};

struct Manager {
    u32 state;
};

extern Manager* g_004620f0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e890(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_004620f0(Value* args) {
    Record* r = stub_0045e890(g_004620f0_0);
    if (!r) {
        return 0;
    }
    int v = fn_00041b4c(args);
    switch (g_004620f0_0->state) {
    case 0:
        r->b = v;
        break;
    case 1:
        break;
    case 2:
    case 3:
        r->c = v;
        break;
    case 10:
        r->a = v;
        break;
    }
    return 1;
}
}
