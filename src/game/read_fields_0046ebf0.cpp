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
struct Record {
    char pad_1[96];
    int id;
    char pad_2[5];
    u8 k;
    char pad_3[2];
};

struct Manager {
    char pad_4[8];
    Record* recs;
};

struct G_ {
    Manager* m;
    char pad_5[4];
    u32 cur;
    int w;
};

extern G_ GG;
extern Manager* g_0046ebf0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0046ebf0(Value* args, int argc) {
    if (GG.cur > 31) {
        return 0;
    }
    if (argc == 0) {
        return 1;
    }
    char* size = fn_00041bd0(args++);
    Record* r = &GG.m->recs[GG.cur];
    r->id = fn_000769b4(&H_, size, 0, -1, 0, 0);
    r->k = 1;
    if (argc == 2) {
        r->k = fn_00041b4c(args);
    }
    GG.w = 0;
    return 1;
}
}
