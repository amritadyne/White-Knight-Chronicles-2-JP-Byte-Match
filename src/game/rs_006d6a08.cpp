#include "wkc2.h"

struct draw { char pad_0[404]; void* f_194; };
struct names { char pad_0[124]; u32 f_7c; };
struct member {              // 464 bytes
    char pad_0[68]; char f_44[49]; char f_75[71]; char f_bc[132]; u64 f_140; char f_148[128]; u16 f_1c8; char pad_1ca[6];
};
struct members { u32 f_0; u8 count; char pad_5[3]; member m[64]; };
struct cursor { char pad_0[6]; short top; };
struct screen {
    char pad_0[75308];
    void* f_1262c;
    char pad_12630[380];
    cursor c;                // 127ac
    char pad_127b4[112];
    int f_12824;
    char pad_12828[10796];
    u32 f_15254;
    char pad_15258[46448];
    u8 f_207c8;
    char pad_207c9[53623];
    members list;            // 2d940
    char pad_end[16705];
    char f_38e89[7][128];
    char f_39209[7][128];
    char f_39589[7][256];
};
extern names g_006d6a08_0;
extern "C" {
int fn_00044684(void*, void*, void*, void*, int);
void fn_00044d28(void*, void*, u32, int, int, int, int, int, int);
int fn_00048e64(void*, int, int);
int fn_0004cffc(void*, void*, int, int);
void fn_0004de8c(void*, void*, u32, u32);
void fn_0004dfc8(void*, void*, u32, int, int);
int fn_0004ea9c(void*, void*, int, int, int);
void* fn_0004eb20(void*, void*, u32, int);
int fn_0004ee0c(void*, void*, u32, int, void*, int);
int fn_0004f778(void*, void*, int, int);
void* fn_006ae4f0(void*, u32);
void* fn_006ae584(void*, int);
void fn_006ae918(void*, u64, void*);
void fn_006ae968(void*, u64, void*);
void fn_006cd4f8(void*, void*, void*, void*, void*);
void fn_00bc2f30(void*, int, int);
int fn_00bc7d00(void*, void*, u32, int);
void fn_006d6a08(screen* s, draw* d) {
    void* v = d->f_194;
    cursor* c = &s->c;
    u16 t = fn_0004f778(d, v, 2175, 0);
    char l[256];
    for (u32 i = 0; i < 7; i++) {
        u16 k = i; k += c->top;
        char* a = s->f_39589[i];
        fn_00bc2f30(a, 0, 256);
        char* b = s->f_38e89[i];
        fn_00bc2f30(b, 0, 128);
        char* e = s->f_39209[i];
        fn_00bc2f30(e, 0, 128);
        if (k < s->list.count) {
            member* m = &s->list.m[k];
            fn_0004dfc8(d, v, (int)i + s->f_12824, 1, 1);
            fn_0004ee0c(d, v, (int)i + fn_00048e64(d, 2174, 650), 0, m->f_148, 0);
            void* w = fn_0004eb20(d, v, (int)i + fn_00048e64(d, 2175, 650), 0);
            fn_00bc2f30(l, 0, 256);
            fn_006cd4f8(s->f_1262c, l, m->f_bc, m->f_44, m->f_75);
            fn_00044684(w, a, l, (void*)t, 0);
            fn_006ae968(s->f_1262c, m->f_140, b);
            fn_006ae918(s->f_1262c, m->f_140, e);
            fn_00044d28(d, v, (int)i + fn_00048e64(d, 2181, 650), 3, m->f_1c8, -3, 0, 0, 0);
            fn_0004dfc8(d, v, (int)i + fn_00048e64(d, 2181, 650), 1, 1);
            fn_0004dfc8(d, v, i + fn_00048e64(d, 2180, 650), 1, 1);
            u32 q = s->f_15254;
            fn_0004de8c(d, v, (int)i + fn_00048e64(d, 2179, 650), q);
            fn_00bc7d00(d, v, (int)i + fn_00048e64(d, 2173, 650), 79);
        } else {
            fn_0004dfc8(d, v, (int)i + s->f_12824, 1, 0);
        }
    }
    if (s->list.count == 0) {
        fn_0004dfc8(d, v, s->f_12824, 1, 1);
        fn_0004dfc8(d, v, fn_00048e64(d, 2181, 650), 1, 0);
        fn_0004dfc8(d, v, fn_00048e64(d, 2180, 650), 1, 0);
        if (s->f_207c8 != 0) {
            int j = fn_00048e64(d, 2174, 650);
            fn_0004ee0c(d, v, j, 0, fn_006ae4f0(s->f_1262c, g_006d6a08_0.f_7c), 0);
        } else {
            int j = fn_00048e64(d, 2174, 650);
            fn_0004ee0c(d, v, j, 0, fn_006ae584(s->f_1262c, 6), 0);
        }
    }
    fn_0004cffc(d, v, 2186, 1);
    if (c->top == 0) {
        fn_0004ea9c(d, v, 2186, 0, 0);
    } else if (c->top >= s->list.count - 7) {
        fn_0004ea9c(d, v, 2186, 1, 0);
    }
}
}
