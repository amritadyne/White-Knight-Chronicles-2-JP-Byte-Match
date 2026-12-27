/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    char c[4];
};

struct Record {
    int a, b;
    Any c;
    int d;
    u16 e;
};

struct Manager {
    char pad_1[8];
    void* heap;
    char pad_2[12];
    void* ok;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004b26ec_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004b26ec(Value* args) {
    if (g_004b26ec_0->recs) {
        if (g_004b26ec_0->count) {
            if (g_004b26ec_0->ok) {
                if (fn_0037a3c4(g_004b26ec_0->heap, 1)) {
                    Record* r = &g_004b26ec_0->recs[g_004b26ec_0->cur];
                    int x = fn_00041b4c(args++);
                    int y = fn_00041b4c(args++);
                    int z = fn_00041b4c(args++);
                    int w = fn_00041b4c(args++);
                    int u = fn_00041b4c(args++);
                    r->a = x;
                    r->b = y;
                    r->c.i = z;
                    r->d = w;
                    r->e = u;
                    g_004b26ec_0->cur++;
                    return 1;
                }
            }
        }
    }
    return 0;
}
}
