// Hand-written: array move helpers (one template, instantiated per
// element type): copy n elements, forward when the destination is
// below the source and backward otherwise; returns n, or 0 when a
// pointer is null or both are the same.
#include "wkc2.h"

template <class E> static inline u32 mm_move(E* d, const E* s, u32 n) {
    if (d && s && d != s) {
        if (d < s) {
            for (u32 i = 0; i < n; i++)
                *d++ = *s++;
        } else {
            E* a = d + n - 1;
            const E* b = s + n - 1;
            for (u32 i = 0; i < n; i++) {
                *a = *b;
                a--;
                b--;
            }
        }
        return n;
    }
    return 0;
}

extern "C" {


struct mm_00be99d8 { u32 w[24]; };
u32 fn_00be99d8(mm_00be99d8* d, const mm_00be99d8* s, u32 n) { return mm_move(d, s, n); }

struct mm_00be9b14 { u32 w[9]; };
u32 fn_00be9b14(mm_00be9b14* d, const mm_00be9b14* s, u32 n) { return mm_move(d, s, n); }

struct mm_00be9c3c { u32 w[4]; };
u32 fn_00be9c3c(mm_00be9c3c* d, const mm_00be9c3c* s, u32 n) { return mm_move(d, s, n); }

struct mm_00be9d0c { u32 w[8]; };
u32 fn_00be9d0c(mm_00be9d0c* d, const mm_00be9d0c* s, u32 n) { return mm_move(d, s, n); }

struct mm_00be9e1c { u32 w[11]; };
u32 fn_00be9e1c(mm_00be9e1c* d, const mm_00be9e1c* s, u32 n) { return mm_move(d, s, n); }

struct mm_00be9f5c { u32 w[3]; };
u32 fn_00be9f5c(mm_00be9f5c* d, const mm_00be9f5c* s, u32 n) { return mm_move(d, s, n); }

struct mm_00bea024 { u16 w; };
u32 fn_00bea024(mm_00bea024* d, const mm_00bea024* s, u32 n) { return mm_move(d, s, n); }

}
