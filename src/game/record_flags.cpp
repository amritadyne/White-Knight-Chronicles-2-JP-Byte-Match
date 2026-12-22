// Flags of the record in use, in one of two tables.
#include "wkc2.h"

struct record_80 {
    char pad_0[76];
    u32 done : 1, busy : 1, dirty : 1, rest : 29;
};

struct record_tables {
    u32 f_0, f_4;
    u8 second;
    u32 f_c, f_10;
    int at_1;
    record_80* table_1;
    u32 f_1c, f_20;
    int at_2;
    record_80* table_2;

    record_80* now() {
        record_80* r;
        if (second) r = &table_2[at_2];
        else r = &table_1[at_1];
        return r;
    }
};

extern "C" {

extern record_tables* g_00449320_0[];
extern record_tables* g_00449394_0[];
extern record_tables* g_00449400_0[];

int fn_00449320(void) {
    record_tables* t = *g_00449320_0;
    t->now()->done = 1;
    return 1;
}

void fn_00449394(void) {
    record_tables* t = *g_00449394_0;
    t->now()->busy = 1;
}

void fn_00449400(void) {
    record_tables* t = *g_00449400_0;
    t->now()->dirty = 1;
}

}
