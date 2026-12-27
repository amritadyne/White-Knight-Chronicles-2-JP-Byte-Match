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
struct Snd {
    u8 z, on, busy, y;
    int id;
    bool st;
};

struct G_ {
    char pad_1[180];
    Snd* size;
};

extern G_ GG;
struct Manager {
    int z;
};

extern Manager* g_0048b45c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Snd* stub_00487454(Snd* size) {
    asm("");
    return (Snd*)1;
}
static __attribute__((noinline)) void stub_004873f8(Snd* size, u32 id) {
    asm("");
}
static __attribute__((noinline)) void stub_00488148(Snd* size, u32 v) {
    asm("");
}
int fn_0048b45c(Value* args) {
    GG.size->id = -1;
    GG.size->st = 0;
    if (!stub_00487454(GG.size)) {
        return 0;
    }
    u32 v = fn_00041b4c(args++);
    u32 id = fn_000769b4(&H_, fn_00041bd0(args), 0, -1, 0, 0);
    stub_004873f8(GG.size, id);
    Snd* q = GG.size;
    q->st = 0;
    if (q->id == 3) {
        if (!q->busy) {
            q->st = 1;
            return 0;
        }
    }
    stub_00488148(q, v);
    return 1;
}
}
