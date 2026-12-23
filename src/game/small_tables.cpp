// One of the thirteen entries.
#include "wkc2.h"

struct small_entry {
    char pad_0[16];
};

struct small_table {
    char pad_0[44];
    small_entry entries[13];
};

extern "C" {



small_entry* fn_009b16f0(small_table* s, u32 i) {
    return i < 13 ? &s->entries[i] : 0;
}

small_entry* fn_009b17c8(small_table* s, u32 i) {
    return i < 13 ? &s->entries[i] : 0;
}

}
