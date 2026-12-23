// Counts the entries that are in use.
#include "wkc2.h"

extern "C" {



struct used_table_003fa2a0 {
    char pad_0[28];
    int v[24];
};

struct used_owner_003fa2a0 {
    u32 f_0;
    used_table_003fa2a0* table;
};

u16 fn_003fa2a0(used_owner_003fa2a0* s) {
    u16 n = 0;
    for (int i = 0; i < 24; i++) {
        if (s->table->v[i] != 0) n++;
    }
    return n;
}

struct used_table_003fa450 {
    char pad_0[136];
    int v[32];
};

struct used_owner_003fa450 {
    u32 f_0;
    used_table_003fa450* table;
};

u16 fn_003fa450(used_owner_003fa450* s) {
    u16 n = 0;
    for (int i = 0; i < 32; i++) {
        if (s->table->v[i] != 0) n++;
    }
    return n;
}

struct used_table_003fa870 {
    char pad_0[13552];
    int v[16];
};

struct used_owner_003fa870 {
    u32 f_0;
    used_table_003fa870* table;
};

u16 fn_003fa870(used_owner_003fa870* s) {
    u16 n = 0;
    for (int i = 0; i < 16; i++) {
        if (s->table->v[i] != 0) n++;
    }
    return n;
}

}
