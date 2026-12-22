// Finds the record with both keys in an object's array of 52-byte records.
#include "wkc2.h"

struct keyed_record {
    u32 pad_0;
    u32 key;
    u32 sub_key;
    char pad_c[40];
};

struct keyed_table {
    u32 pad_0;
    u32 records; // keyed_record*
    u32 pad_8;
    u32 count;
};

extern "C" u32 fn_0043aeb8(keyed_table* a0, u32 a1, u32 a2) {
    u32 r = a0->records;
    u32 found = 0;
    for (int i = 0; i < a0->count; i++, r += 52)
        if (((keyed_record*)r)->key == a1 && ((keyed_record*)r)->sub_key == a2) {
            found = r;
            break;
        }
    return found;
}
