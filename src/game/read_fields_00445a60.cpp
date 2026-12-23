/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[12];
    int v[4];
};

struct Manager {
    char pad_2[8];
    Record* cur;
};

extern Manager* g_00445a60_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00445a60(Value* args) {
    for (u32 i = 0; i < 4; i++) {
        g_00445a60_0->cur->v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
