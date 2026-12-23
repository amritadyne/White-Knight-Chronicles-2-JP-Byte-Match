/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" u32 fn_000769b4(void*, char*, int, int, int, int);
struct Obj_ {
    int x;
};

extern Obj_ H_;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}
struct Msg {
    u32 a;
    u32 b;
    int c;
    u32 r;
    u8 w, v, t, u, size;
    char pad_1[7];
};

struct Manager;

extern "C" void* fn_00275a00(void*);
extern Manager* g_002324bc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
static __attribute__((noinline)) int stub_002313b0(Value* args, int argc) {
    asm("");
    return (int)1;
}
static __attribute__((noinline)) void stub_00230230(Msg* m) {
    asm("");
}
int fn_002324bc(Value* args, int argc) {
    if (argc < 3) {
        return 1;
    }
    u32 x = fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0);
    u32 y = fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0);
    u32 w = fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0);
    u8 v = 0;
    u8 t = 0;
    u8 u = 0;
    int k = 3;
    if (argc != 3) {
        v = fn_00041b4c(args++);
        k = 4;
        if (argc != 4) {
            u = fn_00041b4c(args++);
            k = 5;
            if (argc != 5) {
                t = fn_00041b4c(args++);
                k = 6;
            }
        }
    }
    int z = stub_002313b0(args, argc - k);
    Msg m;
    fn_00275a00(&m);
    m.a = x;
    m.b = y;
    m.r = w;
    m.c = z;
    m.v = v;
    m.u = u;
    m.t = t;
    stub_00230230(&m);
    return 0;
}
}
