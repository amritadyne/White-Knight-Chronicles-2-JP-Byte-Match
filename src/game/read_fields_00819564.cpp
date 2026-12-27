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
struct Manager;

extern "C" u32 fn_003d9f98(void*, u32);
struct Record {
    u32 a, b, c, d;
};

struct T_ {
    char pad_1[1480];
    Record* recs;
    u16 count;
};

struct G1 {
    char pad_2[4352];
    T_* t;
};

struct GA {
    char pad_3[16];
    G1* g;
};

extern GA A_g;
struct B3 {
    char pad_4[264];
    void* t;
};

struct B2 {
    char pad_5[8];
    B3* b;
};

struct B1 {
    char pad_6[108];
    B2* b;
};

struct GB {
    B1* b;
};

extern GB B_g;
extern Manager* g_00819564_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00819564(Value* args) {
    int i = fn_00041b4c(args++);
    char* s1 = fn_00041bd0(args++);
    char* s2 = fn_00041bd0(args++);
    char* s3 = fn_00041bd0(args++);
    char* s4 = fn_00041bd0(args++);
    Record* l = A_g.g->t->recs;
    if (A_g.g->t->count < i) {
        return 0;
    }
    if (!B_g.b->b) {
        return 0;
    }
    if (!B_g.b->b->b) {
        return 0;
    }
    void* t = B_g.b->b->b->t;
    if (!t) {
        return 0;
    }
    Record* r = &l[i];
    r->a = fn_003d9f98(t, fn_000769b4(&H_, s1, 0, -1, 0, 0));
    r->b = fn_003d9f98(t, fn_000769b4(&H_, s3, 0, -1, 0, 0));
    r->c = fn_003d9f98(t, fn_000769b4(&H_, s2, 0, -1, 0, 0));
    r->d = fn_003d9f98(t, fn_000769b4(&H_, s4, 0, -1, 0, 0));
    return 0;
}
}
