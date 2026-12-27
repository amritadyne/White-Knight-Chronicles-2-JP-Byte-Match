/* Three floats of row i of a table, or zero without one. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Vector {
    vf4 m;
    inline void x(vf4 v) { m = vm_set_x(m, v); }
    inline void y(vf4 v) { m = vm_set_y(m, v); }
    inline void z(vf4 v) { m = vm_set_z(m, v); }
};
struct Table {
    char pad_0[12];
    float f[1000];
};
struct Owner {
    int unk_0;
    Table* table;
};
extern "C" void fn_00410238(Owner* p, int i, Vector* v) {
    if (p->table && (u32)i <= 3) {
        ((float*)v)[0] = p->table->f[i * 4 + 764];
        ((float*)v)[1] = p->table->f[i * 4 + 765];
        ((float*)v)[2] = p->table->f[i * 4 + 766];
    } else {
        v->x(VF4(0.0f));
        v->y(VF4(0.0f));
        v->z(VF4(0.0f));
    }
}
extern "C" void fn_00410328(Owner* p, int i, Vector* v) {
    if (p->table && (u32)i <= 3) {
        ((float*)v)[0] = p->table->f[i * 4 + 736];
        ((float*)v)[1] = p->table->f[i * 4 + 737];
        ((float*)v)[2] = p->table->f[i * 4 + 738];
    } else {
        v->x(VF4(0.0f));
        v->y(VF4(0.0f));
        v->z(VF4(0.0f));
    }
}
extern "C" void fn_00410418(Owner* p, int i, Vector* v) {
    if (p->table && (u32)i <= 1) {
        ((float*)v)[0] = p->table->f[i * 4 + 756];
        ((float*)v)[1] = p->table->f[i * 4 + 757];
        ((float*)v)[2] = p->table->f[i * 4 + 758];
    } else {
        v->x(VF4(0.0f));
        v->y(VF4(0.0f));
        v->z(VF4(0.0f));
    }
}
extern "C" void fn_00410508(Owner* p, int i, Vector* v) {
    if (p->table && (u32)i <= 1) {
        ((float*)v)[0] = p->table->f[i * 4 + 728];
        ((float*)v)[1] = p->table->f[i * 4 + 729];
        ((float*)v)[2] = p->table->f[i * 4 + 730];
    } else {
        v->x(VF4(0.0f));
        v->y(VF4(0.0f));
        v->z(VF4(0.0f));
    }
}
