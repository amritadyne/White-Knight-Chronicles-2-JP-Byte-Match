/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct S_;
struct T_;

extern "C" T_* fn_0040b90c(void*);
struct B3 {
    char pad_1[260];
    void* t;
};

struct B2 {
    char pad_2[8];
    B3* b;
};

struct B1 {
    char pad_3[108];
    B2* b;
};

struct GB {
    B1* b;
};

extern GB B_g;
struct S_ {
    char pad_4[136];
    int v[12];
};

struct T_ {
    char pad_5[128];
    S_ size;
};

struct Manager {
    char pad_6[8];
    bool k;
};

extern Manager* g_00496c8c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00496c8c(Value* args) {
    int ret = 1;
    if (g_00496c8c_0->k) {
        int x0 = fn_00041b4c(args++);
        int x1 = fn_00041b4c(args++);
        int x2 = fn_00041b4c(args++);
        int x3 = fn_00041b4c(args++);
        int x4 = fn_00041b4c(args++);
        int x5 = fn_00041b4c(args++);
        int x6 = fn_00041b4c(args++);
        int x7 = fn_00041b4c(args++);
        int x8 = fn_00041b4c(args++);
        int x9 = fn_00041b4c(args++);
        int x10 = fn_00041b4c(args++);
        int x11 = fn_00041b4c(args++);
        T_* t = fn_0040b90c(B_g.b->b->b->t);
        ret = 0;
        if (t) {
            S_* size = &t->size;
            size->v[0] = x0;
            size->v[1] = x1;
            size->v[2] = x2;
            size->v[3] = x3;
            size->v[4] = x4;
            size->v[5] = x5;
            size->v[6] = x6;
            size->v[7] = x7;
            size->v[8] = x8;
            size->v[9] = x9;
            size->v[10] = x10;
            size->v[11] = x11;
            ret = 1;
        }
    }
    return ret;
}
}
