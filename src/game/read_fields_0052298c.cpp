/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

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
    char pad_1[6580];
    V4 c;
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

extern Manager* g_0052298c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0052298c(Value* args, int count, T_* t) {
    if (!GG.on) {
        return 0;
    }
    Q* q = t->q;
    float c[3];
    V4 v;
    for (int i = 0; i < 3; i++) {
        c[i] = fn_00041b4c(args) / 255.0f;
        args++;
    }
    v.v[0] = c[0];
    v.v[1] = c[1];
    v.v[2] = c[2];
    v.v[3] = 1.0f;
    q->c = v;
    return 1;
}
}
