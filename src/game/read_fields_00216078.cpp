/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Obj {
    char pad_1[219];
    u8 count;
    char pad_2[16];
    int list[4];
};

struct Manager {
    int z;
};

struct G_ {
    char pad_3[508];
    Obj* obj;
    void* tab;
};

extern G_ GG;
extern Manager* g_00216078_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) int stub_0021326c(void* t, char* size) {
    asm("");
    return (int)1;
}
bool fn_00216078(Value* args, int argc) {
    if (argc != 1) {
        return 1;
    }
    if (GG.obj->count > 3) {
        return 1;
    }
    char* size = fn_00041bd0(args);
    int v = stub_0021326c(GG.tab, size);
    if (!v) {
        return 1;
    }
    GG.obj->list[GG.obj->count++] = v;
    return 1;
}
}
