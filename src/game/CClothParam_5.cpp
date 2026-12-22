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


struct mm_00bea73c { u32 w[2]; };
u32 fn_00bea73c(mm_00bea73c* d, const mm_00bea73c* s, u32 n) { return mm_move(d, s, n); }

struct mm_00bea7ec { u32 w[2]; };
u32 fn_00bea7ec(mm_00bea7ec* d, const mm_00bea7ec* s, u32 n) { return mm_move(d, s, n); }

}
