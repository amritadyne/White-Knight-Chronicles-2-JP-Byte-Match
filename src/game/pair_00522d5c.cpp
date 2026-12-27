#include "wkc2.h"
/* Script command: copies its values into the fields of the current record. */


struct Value {
    int type, value;
};

struct V4 {
    union {
        float v[4];
        struct {
            float x, y, z, w;
        };
    };
    void set(float a, float b, float c, float d) {
        x = a;
        y = b;
        z = c;
        w = d;
    }
};

struct Q {
    char pad_1[3700]; V4 c; char pad_2[1056]; V4 c2;
};

struct T_ {
    Q* q;
};

struct G_ {
    char pad_2[2];
    bool on;
};

extern G_ GG;
struct Manager {
    int z;
};

extern Manager* g_00522c6c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
extern "C" int fn_00522d5c(Value* args, int count, T_* t) {
    if (!GG.on) {
        return 0;
    }
    Q* q = t->q;
    union { float c[3]; int i[3]; } cc; float* c = cc.c;
    V4 v;
    for (int i = 0; i < 3; ++i) {
        c[i] = fn_00041b4c(args) / 255.0f;
        args++;
    }
    v.v[0] = c[0];
    v.v[1] = c[1];
    v.v[2] = c[2];
    v.v[3] = 1.0f;
    q->c = v; V4 u; u.v[0] = c[0]; u.v[1] = c[1]; u.v[2] = c[2]; u.v[3] = 1.0f; q->c2 = u;
    return 0;
}
}

