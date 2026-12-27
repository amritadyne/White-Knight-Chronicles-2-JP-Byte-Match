/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Manager;
struct Record {
    char pad_1[32];
    int b;
    char pad_2[5];
    u8 a;
    char pad_3[10];
};

extern Manager* g_0049e420_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_0049d30c(Manager* m) {
    asm("");
    return (bool)1;
}
static __attribute__((noinline, pure)) Record* stub_0049d6c4(Manager* m) {
    asm("");
    return (Record*)1;
}
static __attribute__((noinline, pure)) int stub_0049d5d4(Manager* m) {
    asm("");
    return (int)1;
}
int fn_0049e420(Value* args) {
    if (!stub_0049d30c(g_0049e420_0)) {
        return 0;
    }
    Record* r = &stub_0049d6c4(g_0049e420_0)[stub_0049d5d4(g_0049e420_0)];
    int x = fn_00041b4c(args++);
    r->b = fn_00041b4c(args);
    r->a = x;
    return 1;
}
}
