/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    int v;
};

struct Record {
    char pad_1[80];
};

struct Manager {
    int state;
};

extern Manager* g_0045f554_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e6f8(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_0045f554(Value* args) {
    Record* r = stub_0045e6f8(g_0045f554_0);
    if (!r) {
        return 0;
    }
    int v = fn_00041b4c(args);
    Sub* size = 0;
    switch (g_0045f554_0->state) {
    case 13:
        size = (Sub*)(r + 1);
        break;
    }
    if (size) {
        size->v = v;
    }
    return 1;
}
}
