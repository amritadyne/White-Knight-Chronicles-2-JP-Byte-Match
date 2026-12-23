/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[16];
    u32 z : 20;
    u32 bits : 12;
};

struct Manager {
    char pad_2[2916];
    Record* recs;
    char pad_3[2];
    u16 cur;
};

extern Manager* g_00428100_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00428100(Value* args, int argc) {
    Record* r = &g_00428100_0->recs[g_00428100_0->cur];
    int i = 0;
    while (i < argc) {
        if (fn_00041b4c(args++)) {
            r->bits |= 1 << i;
        }
        i++;
    }
    return 1;
}
}
