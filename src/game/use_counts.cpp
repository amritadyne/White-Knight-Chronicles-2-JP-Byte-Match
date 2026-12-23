// Counts one more use of an entry.
#include "wkc2.h"

struct use_entry {
    u32 f_0;
    u16 f_4;
    u16 f_6;
};

struct use_table {
    char pad_0[11520];
    use_entry entries[8];
};

struct use_owner {
    u32 f_0;
    use_table* table;
};

extern "C" {



void fn_00572660(use_owner* s, int i) {
    use_entry* e = &s->table->entries[i];
    e->f_6++;
}

void fn_005726c8(use_owner* s, int i) {
    use_entry* e = &s->table->entries[i];
    e->f_4++;
}

}
