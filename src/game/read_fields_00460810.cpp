/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct B8 {
    u8 v[8];
};

struct Record {
    char pad_1[48];
    B8 b;
};

struct Sub {
    char pad_2[48];
    u8 b[8];
    void set(const u8* size) {
        for (int i = 0; i < 8; i++) {
            b[i] = size[i];
        }
    }
};

struct Manager {
    int state;
};

extern Manager* g_00460810_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e890(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00460810(Value* args) {
    Record* r = stub_0045e890(g_00460810_0);
    if (!r) {
        return 0;
    }
    u8 v[8] = {0};
    v[0] = fn_00041b4c(args++);
    v[1] = fn_00041b4c(args++);
    v[2] = fn_00041b4c(args++);
    v[3] = fn_00041b4c(args++);
    v[4] = fn_00041b4c(args++);
    v[5] = fn_00041b4c(args++);
    v[6] = fn_00041b4c(args++);
    v[7] = fn_00041b4c(args++);
    Sub* size = 0;
    switch (g_00460810_0->state) {
    case 10:
        size = (Sub*)r;
        break;
    }
    if (size) {
        size->set(v);
    }
    return 1;
}
}
