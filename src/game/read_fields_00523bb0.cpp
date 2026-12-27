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
    Quad(const float* p) {
        x = p[0];
        y = p[1];
        z = p[2];
        w = 1.0f;
    }
};

struct Light {
    Quad c, p;
    void set(const float* a, const float* b) {
        p = Quad(a);
        c = Quad(b);
    }
    void set2(const float* a, const float* b) {
        Quad q(a);
        p = q;
        Quad r(b);
        c = r;
    }
    void setp(const Quad& a) {
        p = a;
    }
    void setc(const Quad& a) {
        c = a;
    }
    void vp(Quad a) {
        p = a;
    }
    void vc(Quad a) {
        c = a;
    }
};

struct GG {
    u8 a, b;
    bool on;
};

extern GG G_g;
struct Obj {
    char pad_1[3476];
    Quad a1;
    Quad b1;
    char pad_2[2864];
    Quad a2;
    Quad b2;
};

struct T_ {
    Obj* o;
};

extern "C" {
int fn_00041b4c(Value*);
float fn_00041b94(Value*);
}
struct Manager;
static inline void rgb(Value* args, float* c) {
    for (int i = 0; i < 3; i++) {
        c[i] = fn_00041b4c(args) / 255.0f;
        args++;
    }
}
static inline void xyz(Value* args, float* c) {
    for (int i = 0; i < 3; i++) {
        c[i] = fn_00041b94(args);
        args++;
    }
}
extern Manager* g_00523bb0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
int fn_00523bb0(Value* args, int count, T_* t) {
    if (!G_g.on) {
        return 0;
    }
    Obj* o = t->o;
    float c[3];
    float p[3];
    xyz(args, p);
    rgb(args + 3, c);
    {
        Quad q = Quad(p);
        o->b1 = q;
    }
    {
        Quad q = Quad(c);
        o->a1 = q;
    }
    o->b2 = Quad(p);
    o->a2 = Quad(c);
    return 0;
}
}
