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
struct Manager {
    char pad_1[1776];
    int ok;
};

extern "C" {
void fn_001d8ab8(Manager*);
void fn_001dd540(Manager*, char*, u32, u32);
}
extern Manager* g_001c9210_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_001c9210(Value* args, int argc) {
    if (!g_001c9210_0->ok) {
        fn_001d8ab8(g_001c9210_0);
    }
    char* size = fn_00041bd0(args);
    u32 v = argc > 1 ? fn_00041b4c(args + 1) : 1023;
    fn_001dd540(g_001c9210_0, size, fn_000769b4(&H_, size, 0, -1, 0, 0), v);
    return 1;
}
}
