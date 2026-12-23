/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P {
    int a, b;
};

struct Record {
    P v[3];
};

struct Manager {
    void* ok;
    char pad_1[4];
    Record* recs;
    char pad_2[20];
    u32 count;
};

extern Manager* g_0045aaf4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0045aaf4(Value* args) {
    if (g_0045aaf4_0->ok) {
        if (g_0045aaf4_0->recs) {
            u8 i = fn_00041b4c(args++);
            if (i) {
                if (i <= g_0045aaf4_0->count) {
                    signed char k = i - 1;
                    g_0045aaf4_0->recs[k].v[0].a = fn_00041b4c(args++);
                    g_0045aaf4_0->recs[k].v[0].b = fn_00041b4c(args++);
                    g_0045aaf4_0->recs[k].v[1].a = fn_00041b4c(args++);
                    g_0045aaf4_0->recs[k].v[1].b = fn_00041b4c(args++);
                    g_0045aaf4_0->recs[k].v[2].a = fn_00041b4c(args++);
                    g_0045aaf4_0->recs[k].v[2].b = fn_00041b4c(args++);
                    return 1;
                }
            }
        }
    }
    return 0;
}
}
