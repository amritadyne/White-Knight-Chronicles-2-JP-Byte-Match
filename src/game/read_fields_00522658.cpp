/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" float fn_00041b94(Value*);
union Quad {
    struct {
        float x, y, z, w;
    };
    float v[4];
    Quad() {
    }
    Quad(float a, float b, float c, float d) {
        x = a;
        y = b;
        z = c;
        w = d;
    }
};

struct Obj {
    int x;
    Quad q[512];
};

struct T_ {
    Obj* o;
};

extern "C" {
int fn_00041b4c(Value*);
float fn_00041b94(Value*);
}
struct Manager;
static inline void rgb(float* c, Value* args) {
    for (int i = 0; i < 3; i++) {
        c[i] = fn_00041b4c(args) / 255.0f;
        args++;
    }
}
static inline void xyz(float* c, Value* args) {
    for (int i = 0; i < 3; i++) {
        c[i] = fn_00041b94(args);
        args++;
    }
}
extern Manager* g_00522658_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
int fn_00522658(Value* args, int count, T_* t) {
    Obj* o = t->o;
    float c[3];
    rgb(c, args);
    o->q[273] = Quad(c[0], c[1], c[2], 1.0f);
    o->q[297] = Quad(c[0], c[1], c[2], 1.0f);
    return 0;
}
}
