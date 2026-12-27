/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0003f3ec(char*, char*);
struct Record {
    u8 a, b;
    u8 c;
    int d;
    int e;
    void set(u8 v) {
        c = v != 0;
    }
};

struct Manager {
    char pad_1[48];
    Record* recs;
    char pad_2[4];
    int cur;
};

extern Manager* g_0043c92c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) void stub_0043b948(Manager* m) {
    asm("");
    return (void)1;
}
bool fn_0043c92c(Value* args, int argc) {
    Record* r = &g_0043c92c_0->recs[g_0043c92c_0->cur];
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->d = fn_00041b4c(args++);
    r->e = 0;
    r->set(argc > 3 ? (u8)fn_00041b4c(args++) : 0);
    if (argc > 4) {
        char* size = fn_00041bd0(args);
        if (size) {
            r->e = fn_0003f3ec(size, size);
        }
    }
    stub_0043b948(g_0043c92c_0);
    return 1;
}
}
