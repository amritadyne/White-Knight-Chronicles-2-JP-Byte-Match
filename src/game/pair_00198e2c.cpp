#include "wkc2.h"


struct table_entry {
    char pad_0[136];
    u32 rest : 27, f4 : 1, f3 : 1, f2 : 1, f1 : 1, f0 : 1;
};

struct entry_table {
    table_entry* entries;
    u32 count;

    table_entry* at(u32 i) {
        if (entries == 0 || count <= i) return 0;
        return entries + i;
    }
};

struct table_owner {
    char pad_0[8];
    entry_table table;
};

extern "C" void fn_00198e2c(table_owner* a0, u32 a1, u8 a2) { table_entry* e = a0->table.at(a1); if (!e) return; if (a2 == 0) e->f0 = 0; else e->f0 = 1; }
