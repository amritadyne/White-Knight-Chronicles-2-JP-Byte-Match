/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" float fn_00041b94(Value*);

extern "C" u32 fn_00bc37b0(char*);
struct Sub {
    int z[2];
    u32 a;
    float y, x, w, v;
    int e;
};

struct Obj {
    char pad_1[7428];
    Sub size;
    char pad_2[4];
    bool on;
};

struct Manager {
    char pad_3[60];
    Obj* o;
};

extern Manager* g_001e3520_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
int fn_001e3520(Value* args, int argc) {
    if (argc < 6) {
        return 1;
    }
    Obj* o = g_001e3520_0->o;
    char* size = fn_00041bd0(args++);
    float x = fn_00041b94(args++);
    float y = fn_00041b94(args++);
    float z = fn_00041b94(args++);
    float w = fn_00041b94(args++);
    int e = fn_00041b4c(args++);
    Sub* q = &o->size;
    u32 id = fn_00bc37b0(size);
    q->e = e;
    o->on = 1;
    q->x = x;
    q->y = y;
    q->v = z;
    q->w = w;
    q->a = id;
    return 0;
}
}
