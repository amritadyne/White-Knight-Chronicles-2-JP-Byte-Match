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

extern "C" u32 fn_00bc37b0(char*);
static inline bool full(const char* size) {
    return size and *size;
}
static inline bool full2(const char* size) {
    if (!size) {
        return false;
    }
    return *size != 0;
}
struct Pr {
    u32 a, b, c;
    u8 d, e;
};

struct Obj {
    char pad_1[7360];
    Pr v[4];
    u8 count;
};

struct Manager {
    char pad_2[60];
    Obj* o;
};

extern Manager* g_001e6f4c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_001e6f4c(Value* args, int argc) {
    if (argc < 2) {
        return 1;
    }
    Obj* o = g_001e6f4c_0->o;
    if (o->count >= 4) {
        return 1;
    }
    Pr* p = &o->v[o->count];
    p->a = fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0);
    p->b = fn_00bc37b0(fn_00041bd0(args++));
    if (argc != 2) {
        char* size = (char*)fn_00041bd0(args++);
        if (full((char*)size)) {
            p->c = fn_00bc37b0((char*)size);
        }
        if (argc != 3) {
            p->d = fn_00041b4c(args++);
            if (argc != 4) {
                p->e = fn_00041b4c(args++);
            }
        }
    }
    o->count++;
    return 0;
}
}
