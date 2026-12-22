// Script calls that prepare a list: they read the number of entries, allocate
// it from the block the mode has loaded and switch the mode's state.
#include "wkc2.h"

struct entry_12 {
    u32 v[3];
};
struct entry_20 {
    u32 v[5];
};

template <int source_at, int list_at> struct mode {
    u32 state;
    char pad_4[source_at - 4];
    void* source;
    char pad_s[list_at - source_at - 4];
    void* entries;
    u32 count;
    u32 pos;
};

extern "C" {

void* fn_00031c3c(void*, u32, int, int);
void* fn_0037a39c(void*, int);
u32 fn_00041b4c(void*);
void fn_00bc2f30(void*, int, u32);

#define PREPARE_LIST(address, entry, source_at, list_at, number)               \
    extern mode<source_at, list_at>* g_##address##_0;                          \
    int fn_##address(void* args) {                                             \
        if (!g_##address##_0->source)                                          \
            return 0;                                                          \
        void* block = fn_0037a39c(g_##address##_0->source, 0);                 \
        if (!block)                                                            \
            return 0;                                                          \
        u32 count = fn_00041b4c(args);                                         \
        int size = count * sizeof(entry);                                      \
        if (size == 0) {                                                       \
            g_##address##_0->entries = 0;                                      \
        } else {                                                               \
            g_##address##_0->entries = fn_00031c3c(block, size, 16, 0);        \
            fn_00bc2f30(g_##address##_0->entries, 0, size);                    \
        }                                                                      \
        g_##address##_0->count = count;                                        \
        g_##address##_0->pos = 0;                                              \
        g_##address##_0->state = number;                                       \
        return 1;                                                              \
    }

PREPARE_LIST(00451a70, entry_12, 304, 356, 27)
PREPARE_LIST(00451b94, entry_12, 304, 344, 26)
PREPARE_LIST(00451cb8, entry_12, 304, 332, 25)
PREPARE_LIST(00451ddc, entry_12, 304, 320, 24)
PREPARE_LIST(00451f00, entry_12, 304, 308, 23)
PREPARE_LIST(00452148, entry_12, 168, 280, 21)
PREPARE_LIST(00452390, entry_12, 168, 256, 19)
PREPARE_LIST(004524b4, entry_12, 168, 244, 18)
PREPARE_LIST(00452820, entry_12, 168, 208, 15)
PREPARE_LIST(00452a68, entry_12, 168, 184, 13)
PREPARE_LIST(00452b8c, entry_12, 168, 172, 12)
PREPARE_LIST(004aba74, entry_20, 56, 60, 4)
PREPARE_LIST(004abb98, entry_20, 24, 28, 3)

}
