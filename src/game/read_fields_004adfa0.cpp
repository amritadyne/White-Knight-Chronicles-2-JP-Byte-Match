/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" u32 fn_000769b4(void*, char*, int, int, int, int);
struct Obj_ {
    int x;
};

extern Obj_ H_;
struct Record {
    int a, b;
    u32 c;
    u32 d;
    int e;
};

struct Manager {
    int state;
    char pad_1[24];
    Record* r1;
    char pad_2[4];
    int i1;
    char pad_3[20];
    Record* r2;
    char pad_4[4];
    int i2;
};

static inline Record* cur(Manager* m) {
    switch (m->state) {
    case 3:
        return &m->r1[m->i1];
    case 4:
        return &m->r2[m->i2];
    }
    return 0;
}
extern Manager* g_004adfa0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) bool stub_004aaec8(Manager* m) {
    asm("");
    return (bool)1;
}
static __attribute__((noinline)) void stub_004ab154(Manager* m) {
    asm("");
    return (void)1;
}
int fn_004adfa0(Value* args) {
    Manager* m = g_004adfa0_0;
    if (!stub_004aaec8(m)) {
        return 0;
    }
    Record* r = 0;
    switch (m->state) {
    case 3:
        r = &m->r1[m->i1];
        break;
    case 4:
        r = &m->r2[m->i2];
        break;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    char* size = fn_00041bd0(args);
    r->a = x;
    r->b = y;
    r->c = (u32)size;
    r->d = fn_000769b4(&H_, size, 0, -1, 0, 0);
    stub_004ab154(g_004adfa0_0);
    return 1;
}
}
