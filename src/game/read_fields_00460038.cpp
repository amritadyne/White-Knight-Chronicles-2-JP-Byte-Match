/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P2 {
    u16 a, b;
};

union U1 {
    char c;
};

struct Q2 {
    u8 a, b;
};

struct Q3 {
    char a;
    bool b;
};

struct Q4 {
    bool a;
    u8 b;
};

struct Record {
    char pad_1[4];
    int size;
};

struct Manager {
    int state;
};

extern Manager* g_00460038_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e6f8(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00460038(Value* args) {
    Record* r = stub_0045e6f8(g_00460038_0);
    if (!r) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args);
    P2* p = 0;
    Q4* q = 0;
    switch (g_00460038_0->state) {
    case 11:
        p = (P2*)((char*)r + 56);
        q = (Q4*)((char*)r + 76);
        break;
    case 14:
        p = (P2*)((char*)r + 62);
        q = (Q4*)((char*)r + 86);
        break;
    }
    if (p) {
        p->a = x;
        p->b = y;
    }
    if (q) {
        *(char*)&q->b = z;
        *(char*)&q->a = 0;
    }
    return 1;
}
}
