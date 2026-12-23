/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    char c[4];
};

struct Record {
    char pad_1[4];
    Any b;
    int c;
    int a;
};

struct Manager {
    char pad_2[12];
    void* heap;
    Record* recs;
    char pad_3[4];
    int cur;
};

extern Manager* g_00438aa0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00436534(Manager* m, int k) {
    asm("");
    return (bool)1;
}
int fn_00438aa0(Value* args) {
    if (!stub_00436534(g_00438aa0_0, -1)) {
        return 0;
    }
    if (!fn_0037a3c4(g_00438aa0_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_00438aa0_0->recs[g_00438aa0_0->cur];
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    char* z = fn_00041bd0(args);
    *(int*)&r->c = (int)z;
    *(int*)&r->a = x;
    r->b.i = y;
    return 1;
}
}
