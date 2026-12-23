/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct It {
    int a, b;
    void* c;
    int d;
    u16 e;
    u8 f, g;
    char pad_1[40];
};

struct Record {
    int id;
    It* list;
    int z;
};

struct Manager {
    u16 k;
    char pad_2[26];
    int cur;
    Record* recs;
};

extern Manager* g_004341b0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) int stub_00433b1c(Manager* m, void* x) {
    asm("");
    return (int)1;
}
static __attribute__((noinline)) int stub_00433ae0(Manager* m, u32 x) {
    asm("");
    return (int)1;
}
int fn_004341b0(Value* args) {
    if (!g_004341b0_0->recs[g_004341b0_0->cur].list) {
        return 0;
    }
    It* p = &g_004341b0_0->recs[g_004341b0_0->cur].list[g_004341b0_0->k];
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    void* c = (void*)fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    int q = fn_00041b4c(args++);
    int w = fn_00041b4c(args++);
    int f = fn_00041b4c(args++);
    p->a = x;
    p->b = y;
    p->c = c;
    p->d = f;
    p->e = w;
    p->g = q;
    p->f = z;
    stub_00433b1c(g_004341b0_0, (void*)c);
    stub_00433ae0(g_004341b0_0, f);
    return 1;
}
}
