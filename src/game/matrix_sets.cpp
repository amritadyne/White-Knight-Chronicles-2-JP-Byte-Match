// Sets an object's matrix.
#include "wkc2.h"

struct matrix {
    vec r[4];

    void set(const matrix& o) {
        vec x = o.r[0];
        vec y = o.r[1];
        vec z = o.r[2];
        vec w = o.r[3];
        r[0] = x;
        r[1] = y;
        r[2] = z;
        r[3] = w;
    }
};

extern "C" {



struct matrix_owner_001aacb4 {
    char pad_0[752];
    matrix m;
};

void fn_001aacb4(matrix_owner_001aacb4* s, const matrix* m) {
    s->m.set(*m);
}

struct matrix_owner_004d8f68 {
    char pad_0[48];
    matrix m;
};

void fn_004d8f68(matrix_owner_004d8f68* s, const matrix* m) {
    s->m.set(*m);
}

struct matrix_owner_00aeccc4 {
    char pad_0[80];
    matrix m;
};

void fn_00aeccc4(matrix_owner_00aeccc4* s, const matrix* m) {
    s->m.set(*m);
}

}
