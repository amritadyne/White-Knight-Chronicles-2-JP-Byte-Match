/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct T_;

extern "C" {
T_* fn_0040b90c(void*);
void fn_0003996c(void*, int, int);
void fn_00bc2f10(char*, char*, u32);
}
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
struct Pt {
    u8 on;
    char pad_4[31];
    int v;
};

struct S_ {
    int w;
    char r[376];
    u16 z;
};

struct T_ {
    char name[32];
    u32 id;
    Pt a, b;
    char pad_5[20];
    S_ size;
};

struct Manager {
    void* o;
    char pad_6[4];
    bool k;
};

extern Manager* g_00497084_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00497084(Value* args) {
    g_00497084_0->k = 0;
    char* size = fn_00041bd0(args++);
    int id = fn_00041b4c(args++);
    int w = fn_00041b4c(args++);
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    T_* t = fn_0040b90c(B_g.b->b->b->t);
    if (!t) {
        return 0;
    }
    if (id != t->id) {
        fn_0003996c(g_00497084_0->o, 300, 1);
        return 1;
    }
    S_* q = &t->size;
    g_00497084_0->k = 1;
    t->name[0] = 0;
    if (size) {
        fn_00bc2f10(t->name, size, 31);
        t->name[31] = 0;
    }
    if (!t->a.on or !t->a.v) {
        t->a.on = 0;
        t->a.v = x;
    }
    if (!t->b.on or !t->b.v) {
        t->b.on = 0;
        t->b.v = y;
    }
    q->w = w;
    q->z = z;
    return 1;
}
}
