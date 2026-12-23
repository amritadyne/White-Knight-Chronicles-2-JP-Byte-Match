#include "wkc2.h"
// Sorts a table's records by their id with a cocktail sort (one pass up, one
// down, until a pass swaps nothing), so that they can be searched.
struct Record {
    u32 a;
    u32 id;
    char c[76];
};
// The temporaries are as large as the record of the table sorted by
// fn_00462968, so the original shares or copied that type.
struct Larger {
    Record record;
    char more[8];
};
struct Table {
    char pad_0[196];
    Record* list;
    char pad_f8[4];
    int count;
};
extern Table* g_table;

// Unused here, but kept: with a second function in the file GCC numbers its
// declarations so that `i <= last` compares in the original's order.
static inline Record* record_at(int i) { return &g_table->list[i]; }

extern "C" {
// Is the table loaded? It only reads memory, which GCC sees in the original.
static __attribute__((noinline, pure)) bool stub_0045e48c(Table* table) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(table)); return r; }

int fn_0046301c() {
    Table* table = g_table;
    bool ret = false;
    if (stub_0045e48c(table)) {
        Larger t, t2;             // 92 bytes for an 84-byte record
        int lo = 0;
        int hi = table->count - 1;
        u8 swapped;
        do {
            swapped = false;
            {
                int first = lo;
                int last = hi;
                Record* p = &g_table->list[first];
                Record* q = p + 1;
                for (int i = first + 1; i <= last; i++) {
                    if (p->id >= q->id) {
                        __builtin_memcpy(&t, p, sizeof(Record));
                        __builtin_memcpy(p, q, sizeof(Record));
                        __builtin_memcpy(q, &t, sizeof(Record));
                        swapped = true;
                    }
                    p = q;
                    q++;
                }
            }
            if (!swapped)
                break;
            hi--;
            swapped = false;
            {
                Record* p = &g_table->list[hi];
                Record* q = p - 1;
                for (int j = hi - 1; j >= lo; j--) {
                    if (q->id >= p->id) {
                        __builtin_memcpy(&t2, q, sizeof(Record));
                        __builtin_memcpy(q, p, sizeof(Record));
                        __builtin_memcpy(p, &t2, sizeof(Record));
                        swapped = true;
                    }
                    p = q;
                    q--;
                }
            }
            lo++;
        } while (swapped);
        ret = true;
    }
    return ret;
}
}
