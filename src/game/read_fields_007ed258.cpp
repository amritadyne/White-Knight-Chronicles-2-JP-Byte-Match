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
struct T_;
struct Manager {
    char pad_1[76];
    T_* t;
};

extern Manager* g_007ed258_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) void stub_007e5834(T_* t, u32 id, u32 x, u8 y, u8 z, u8 w) {
    asm("");
}
bool fn_007ed258(Value* args) {
    char* size = fn_00041bd0(args++);
    u32 x = fn_00041b4c(args++);
    u8 y = fn_00041b4c(args++);
    u8 z = fn_00041b4c(args++);
    u8 w = fn_00041b4c(args++);
    if (g_007ed258_0->t) {
        stub_007e5834(g_007ed258_0->t, fn_000769b4(&H_, size, 0, -1, 0, 0), x, y, z, w);
    }
    return 0;
}
}
