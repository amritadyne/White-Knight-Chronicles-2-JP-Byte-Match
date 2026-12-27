/* Four script values stored as bytes of the current entry. */
#include "wkc2.h"

struct Value {
    int type;
    int value;
};
struct Entry {
    char pad_0[30];
    s8 bytes[4];
    char f_22[10];
};
struct Table {
    char pad_0[48];
    Entry* list;
    u32 f_34;
    int current;
    inline Entry* entry() { return &list[current]; }
};
extern Table* g_00437734_0;
extern "C" {
int fn_00041b4c(void*);
static __attribute__((noinline)) bool stub_00436534(Table* a, int b) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b)); return r; }
int fn_004377d4(Value* a) {
    Table* t = g_00437734_0;
    if (!stub_00436534(t, -1)) {
        return 0;
    }
    Entry* e = t->entry();
    for (int i = 0; i < 4; i++) {
        e->bytes[i] = fn_00041b4c(a++);
    }
    return 1;
}
}
