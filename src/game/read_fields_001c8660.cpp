/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Manager;

extern "C" void fn_001d5d80(Manager*, char*, char*, u8);
extern Manager* g_001c8660_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_001c8660(Value* args, int argc) {
    if (argc < 2) {
        return 1;
    }
    char* size = fn_00041bd0(args++);
    char* t = fn_00041bd0(args++);
    u8 v = 0;
    if (argc > 2) {
        u32 w = fn_00041b4c(args);
        v = w > 255 ? 255 : w;
    }
    fn_001d5d80(g_001c8660_0, size, t, v);
    return 0;
}
}
