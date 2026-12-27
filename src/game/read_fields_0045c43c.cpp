/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0003f3ec(char*, char*);
struct Record {
    char* count;
    int t;
    int a, b;
    u16 c, d;
    u32 f : 1, g : 31;
};

struct Manager {
    void* ok;
    Record* recs;
    char pad_1[2];
    u16 cur;
};

extern Manager* g_0045c43c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0045c43c(Value* args) {
    int ret = 0;
    if (g_0045c43c_0->ok) {
        Record* r = &g_0045c43c_0->recs[g_0045c43c_0->cur];
        r->a = fn_00041b4c(args++);
        r->c = fn_00041b4c(args++);
        r->b = fn_00041b4c(args++);
        r->d = fn_00041b4c(args++);
        r->f = fn_00041b4c(args++) != 0;
        char* size = fn_00041bd0(args++);
        r->t = 0;
        if (size) {
            r->t = fn_0003f3ec(size, size);
        }
        r->count = fn_00041bd0(args++);
        g_0045c43c_0->cur++;
        ret = 1;
    }
    return ret;
}
}
