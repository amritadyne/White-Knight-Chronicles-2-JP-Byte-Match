#include "wkc2.h"

struct point { int f_0, f_4, f_8, f_c, f_10, f_14, f_18, f_1c; };
struct track { char pad_0[12]; int f_c; char pad_10[64]; u32 f_50; char pad_54[16]; u32 f_64; char pad_68[16]; u32 f_78; };
struct owner { u32 f_0; track* f_4; };
struct value { char f_0[5]; };
struct key_entry { u32 key; u32 value; };
struct table { char pad_0[136]; u32 f_88; u32 f_8c; u32 f_90; int f_94; };
struct name { u32 f_0; };
extern table g_00199384_0;
extern "C" {
u32 fn_00086cdc(value*);
float fn_00086d34(value*);
int fn_00086dd0(value*);
bool fn_0007d5cc(name*);
int fn_0007d644(name*, name*);
void fn_0018c74c(point*, int, float, float, float, float, float, float);
void fn_0018c8a4(point*, float, int, int, int, int, float, float);
}
struct mk : point { mk(int m, float a, float b, float c, float d, float e, float f = 0.0f) { fn_0018c74c(this, m, a, b, c, d, e, f); } mk(float a, int i, int j, int k, int l, float b, float c = 0.0f) { fn_0018c8a4(this, a, i, j, k, l, b, c); } };
static inline int find(table* t, const name& k) {
    int r = -1;
    if (fn_0007d5cc((name*)&k)) {
    int lo = 0;
    int len = t->f_94;
    while (len > 0) {
        len >>= 1;
        int mid = lo + len;
        if ((u32)mid < t->f_8c) {
            name e;
            e.f_0 = ((key_entry*)t->f_88)[mid].key;
            int c = fn_0007d644((name*)&k, &e);
            if (c == 0) r = mid;
            else if (c > 0) lo = mid;
        }
    }
    }
    return r;
}
static inline key_entry* at(table* t, u32 i) {
    if (t->f_88 == 0 || i >= t->f_8c) return 0;
    return (key_entry*)(t->f_88 + i * 8);
}
static inline key_entry* get(table* t, u32 h) {
    if (t->f_88 == 0) return 0;
    name k;
    k.f_0 = h;
    return at(t, find(t, k));
}
static inline u32 addA(track* t, value* a, int n) {
        if (n != 7 && n != 8) return 3;
    switch (n) {
    case 7: {
        point* o = (point*)(t->f_50 + t->f_64 * 32);
        float x = fn_00086d34(&a[1]);
        int i = fn_00086dd0(&a[2]);
        int j = fn_00086dd0(&a[3]);
        int k = fn_00086dd0(&a[4]);
        int l = fn_00086dd0(&a[5]);
        float y = fn_00086d34(&a[6]);
        *o = mk(x, i, j, k, l, y);
        t->f_64++;
    break; }
    case 8: {
        point* o = (point*)(t->f_50 + t->f_64 * 32);
        float x = fn_00086d34(&a[1]);
        int i = fn_00086dd0(&a[2]);
        int j = fn_00086dd0(&a[3]);
        int k = fn_00086dd0(&a[4]);
        int l = fn_00086dd0(&a[5]);
        float y = fn_00086d34(&a[6]);
        float z = fn_00086d34(&a[7]);
        *o = mk(x, i, j, k, l, y, z);
        t->f_64++;
    break; }
    }
    return 1;
}
static inline u32 addB(track* t, value* a, int n, int m) {
        if (n != 6 && n != 7) return 3;
    switch (n) {
    case 6: {
        point* o = (point*)(t->f_50 + t->f_64 * 32);
        float x = fn_00086d34(&a[1]);
        float y = fn_00086d34(&a[2]);
        float z = fn_00086d34(&a[3]);
        float u = fn_00086d34(&a[4]);
        float v = fn_00086d34(&a[5]);
        *o = mk(m, x, y, z, u, v);
        t->f_64++;
    break; }
    case 7: {
        point* o = (point*)(t->f_50 + t->f_64 * 32);
        float x = fn_00086d34(&a[1]);
        float y = fn_00086d34(&a[2]);
        float z = fn_00086d34(&a[3]);
        float u = fn_00086d34(&a[4]);
        float v = fn_00086d34(&a[5]);
        float w = fn_00086d34(&a[6]);
        *o = mk(m, x, y, z, u, v, w);
        t->f_64++;
    break; }
    }
    return 1;
}
extern "C" u32 fn_00199384(owner* p, value* a, int n) {
    if (n == 0) return 3;
    track* t = p->f_4;
    if (t->f_c != 2) return 0;
    if (t->f_50 == 0 || t->f_64 >= t->f_78) return 0;
    u32 h = fn_00086cdc(a);
    if (g_00199384_0.f_88 == 0) return 1;
    name k;
    k.f_0 = h;
    key_entry* e = at(&g_00199384_0, find(&g_00199384_0, k));
    if (e == 0) return 1;
    int m = (int)e->value;
    if (m == 0) return addA(t, a, n);
    return addB(t, a, n, m);
}
