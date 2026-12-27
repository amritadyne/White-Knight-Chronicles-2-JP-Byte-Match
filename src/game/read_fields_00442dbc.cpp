/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0003f3ec(char*, char*);
union Any {
    int i;
    char c[4];
};

struct It {
    int a;
    int b;
    int c;
    u16 d;
    u8 e;
};

struct Record {
    int z;
    It* list;
    int w;
};

struct Manager {
    char pad_1[20];
    u32 count;
    u32 cur;
    Record* recs;
    char pad_2[24];
    u16 k;
};

extern Manager* g_00442dbc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00441100(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_00442dbc(Value* args, int argc) {
    if (!stub_00441100(g_00442dbc_0)) {
        return 0;
    }
    if (g_00442dbc_0->cur >= g_00442dbc_0->count) {
        return 0;
    }
    It* p = &g_00442dbc_0->recs[g_00442dbc_0->cur].list[g_00442dbc_0->k];
    p->a = fn_00041b4c(args++);
    p->d = fn_00041b4c(args++);
    p->e = fn_00041b4c(args++);
    if (argc > 4) {
        char* size = fn_00041bd0(args++);
        p->b = fn_0003f3ec(size, size);
        p->c = fn_00041b4c(args++);
    }
    g_00442dbc_0->k++;
    return 1;
}
}
