/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" {
int fn_00bc2f00(char*);
void fn_00bc2f10(void*, char*, u32);
}
struct Record {
    char pad_1[20];
    char size[8];
    char pad_2[12];
};

struct Manager {
    char pad_3[164];
    Record* recs;
    char pad_4[4];
    int cur;
};

extern Manager* g_0046687c_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0046687c(Value* args) {
    Record* r = &g_0046687c_0->recs[g_0046687c_0->cur];
    if (!r) {
        return 0;
    }
    char* size = fn_00041bd0(args);
    if (!size) {
        return 0;
    }
    u32 count = fn_00bc2f00(size);
    if (count > 6) {
        return 1;
    }
    fn_00bc2f10(r->size, size, count);
    r->size[count] = 0;
    return 1;
}
}
