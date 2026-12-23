/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[32];
    u16 v;
};

struct Manager {
    int state;
};

extern Manager* g_00461d90_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e890(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00461d90(Value* args) {
    Record* r = stub_0045e890(g_00461d90_0);
    if (!r) {
        return 0;
    }
    int v = fn_00041b4c(args);
    switch (g_00461d90_0->state) {
    case 2:
    case 3:
    case 4:
    case 5:
    case 6:
    case 7:
    case 8:
    case 11:
    case 12:
    case 13:
    case 14:
        r->v = v;
        break;
    }
    return 1;
}
}
