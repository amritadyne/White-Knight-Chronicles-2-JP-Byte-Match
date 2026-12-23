/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Manager;
struct Record {
    char pad_1[20];
    int a;
    int b;
    int c;
    int d;
};

extern Manager* g_004a1f2c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_0049d30c(Manager* m) {
    asm("");
    return (bool)1;
}
static __attribute__((noinline, pure)) Record* stub_0049d654(Manager* m) {
    asm("");
    return (Record*)1;
}
static __attribute__((noinline, pure)) int stub_0049d5d4(Manager* m) {
    asm("");
    return (int)1;
}
int fn_004a1f2c(Value* args) {
    if (!stub_0049d30c(g_004a1f2c_0)) {
        return 0;
    }
    Record* q = stub_0049d654(g_004a1f2c_0);
    Record* r = &q[stub_0049d5d4(g_004a1f2c_0)];
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = fn_00041b4c(args);
    return 1;
}
}
