/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct V2_ {
    u16 x, y;
};

static inline void set(V2_* v, int x, int y) {
    v->x = x;
    v->y = y;
}
struct Sub {
    char pad_1[24];
    V2_ args[8];
    V2_ b[3];
};

struct Record {
    char pad_2[32];
    Sub* list;
    int z[2];
};

struct Manager {
    char pad_3[4];
    u16 k;
    char pad_4[1310];
    int cur;
    Record* recs;
};

extern Manager* g_0044bdb4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0044bdb4(Value* args) {
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    int w = fn_00041b4c(args);
    Sub* size = &g_0044bdb4_0->recs[g_0044bdb4_0->cur].list[g_0044bdb4_0->k];
    set(&size->args[0], x, z);
    set(&size->b[0], y, w);
    return 1;
}
}
