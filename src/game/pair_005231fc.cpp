#include "wkc2.h"
struct E32 { char z[32]; };
/* Script command: copies its values into the fields of the current record. */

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
struct LL { int a; Quad c; int z[3]; Quad b; }; struct Obj { char p[4180]; Quad l[10][2]; Quad m[10][2]; };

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
extern Manager* g_005231fc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
extern "C" int fn_005231fc(Value* args, int count, T_* t) {
    Obj* o = t->o; int n = fn_00041b4c(args++); float c[3]; float p[3]; xyz(args, p); rgb(args + 3, c); { Quad q = Quad(p); o->l[n][0] = q; } { Quad q = Quad(c); o->l[n][1] = q; } o->m[n][0] = Quad(p); o->m[n][1] = Quad(c);
    return 0;
}
}

