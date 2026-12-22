// Opening a data block and its reader: ten classes hold the pair at another
// offset, each with its own function that closes the old one.
#include "wkc2.h"

struct block_reader {
    void* block;
    u32 reader;
};

template <int offset> struct reader_owner {
    char pad[offset];
    block_reader r;
};

extern "C" {

void* fn_00032510(int, void*);
void fn_00033e5c(void*, void*, void*, void*, void*);
int fn_0037a360(void*);
void* fn_0037a39c(void*, int);
void* fn_0037a3c4(u32, int);

#define OPEN_BLOCK(name, close, offset)                                        \
    static void __attribute__((noinline)) close(void* p0) {                    \
        __asm__ volatile ("" : : "r"(p0));                                     \
    }                                                                          \
    int name(reader_owner<offset>* a0, void* a1, void* a2, u32 a3) {           \
        if ((int)a1 != 0) {                                                    \
            if ((int)a2 != 0) {                                                \
                if (a3 == 0)                                                   \
                    return 0;                                                  \
                if ((fn_0037a360(a1) & 0xff) == 0)                             \
                    return 0;                                                  \
                close(a0);                                                     \
                a0->r.block = a1;                                              \
                void* t2 = fn_0037a39c(a1, 0);                                 \
                void* t3 = fn_00032510(40, t2);                                \
                a0->r.reader = (u32)t3;                                        \
                if ((int)t3 == 0)                                              \
                    return 0;                                                  \
                void* t4 = fn_0037a3c4((u32)a0->r.block, 1);                   \
                fn_00033e5c(t3, a2, (void*)a3, t2, t4);                        \
                return 1;                                                      \
            }                                                                  \
        }                                                                      \
        return 0;                                                              \
    }

OPEN_BLOCK(fn_0043954c, stub_00436684, 92)
OPEN_BLOCK(fn_0043c2bc, stub_0043bbfc, 60)
OPEN_BLOCK(fn_0043d128, stub_0043cc54, 24)
OPEN_BLOCK(fn_004699f0, stub_0045f210, 256)
OPEN_BLOCK(fn_00496260, stub_00494238, 48)
OPEN_BLOCK(fn_00497e0c, stub_004942b0, 88)
OPEN_BLOCK(fn_00497f40, stub_00494298, 80)
OPEN_BLOCK(fn_00498074, stub_00494280, 72)
OPEN_BLOCK(fn_004981a8, stub_00494268, 64)
OPEN_BLOCK(fn_004982dc, stub_00494250, 56)

}
