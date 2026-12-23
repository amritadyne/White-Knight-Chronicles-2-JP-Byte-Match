/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

// Unused: the order of two operands follows the number of declarations.
extern int unused_0, unused_1, unused_2, unused_3, unused_4, unused_5, unused_6, unused_7, unused_8, unused_9, unused_10, unused_11, unused_12, unused_13, unused_14, unused_15, unused_16, unused_17, unused_18, unused_19, unused_20, unused_21, unused_22, unused_23, unused_24, unused_25, unused_26, unused_27, unused_28, unused_29, unused_30, unused_31, unused_32, unused_33, unused_34, unused_35, unused_36, unused_37, unused_38, unused_39, unused_40, unused_41, unused_42, unused_43, unused_44, unused_45, unused_46, unused_47, unused_48, unused_49, unused_50, unused_51, unused_52, unused_53, unused_54, unused_55, unused_56, unused_57, unused_58, unused_59;

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Manager;
struct R36 {
    int a;
    u16 b, c;
    float d, e, f, g, heap_ptr, i, j;
};

struct Q {
    int a;
    u32 count, cur;
    R36* recs;
};

struct G_ {
    int a;
    Q* q;
};

extern G_ g_0043fda8_0;


extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
static __attribute__((noinline)) bool stub_0043f4f0(Q* m) {
    asm("");
    return (bool)1;
}
int fn_0043fda8(Value* args, int argc) {
    Q* q = g_0043fda8_0.q;
    if (!stub_0043f4f0(q)) {
        return 0;
    }
    if (q->count <= q->cur) {
        return 0;
    }
    R36* r = &q->recs[q->cur];
    r->a = 0;
    r->b = 0;
    r->c = 0;
    r->d = 1.0f;
    r->e = 1.0f;
    r->f = 1.0f;
    r->g = 0;
    r->heap_ptr = 0;
    r->i = 0;
    r->j = 0;
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = fn_00041b4c(args++);
    float x = fn_00041b94(args++);
    float y = fn_00041b94(args++);
    float z = fn_00041b94(args++);
    r->d = x;
    r->e = y;
    r->f = z;
    float u = fn_00041b94(args++);
    float v = fn_00041b94(args++);
    float w = fn_00041b94(args++);
    r->g = u;
    r->heap_ptr = v;
    r->i = w;
    if (argc > 9) {
        args++;
        if (argc > 11) {
            args++;
            r->j = fn_00041b94(args) * 0.01745329238474369f;
        }
    }
    g_0043fda8_0.q->cur++;
    return 1;
}
}
