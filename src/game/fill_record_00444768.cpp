/* A script's values (type and value each) stored as a new table record. */
#include "wkc2.h"

struct Value {
    int type;
    int value;
};
struct Record {
    int a;
    int b;
    int c;
    int d;
    char pad_10[16];
    u16 kind;
};
struct Table {
    char pad_0[4];
    u32 max;
    u32 count;
    Record* list;
};
extern Table* g_00444768_0;
extern "C" {
int fn_00041b4c(Value*);
static __attribute__((noinline, pure)) bool stub_00442f2c(Table* a) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a)); return r; }
int fn_00444768(Value* a) {
    Table* t = g_00444768_0;
    if (!stub_00442f2c(t)) {
        return 0;
    }
    if (t->count >= t->max) {
        return 0;
    }
    Record* e = &t->list[t->count];
    e->a = fn_00041b4c(a++);
    e->b = fn_00041b4c(a++);
    e->kind = fn_00041b4c(a++);
    e->c = fn_00041b4c(a++);
    e->d = fn_00041b4c(a++);
    g_00444768_0->count++;
    return 1;
}
}
