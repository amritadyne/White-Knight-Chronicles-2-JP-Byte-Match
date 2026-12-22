// Hand-written: release of an array of effect records (destroy each,
// free the block, clear the pointer and the count); returns 0 when the
// heap or the array is missing. One template over the record type.
#include "wkc2.h"

extern "C" {
void fn_00c499a4(void*);
void fn_00c49810(void*);
void fn_00bccc40(void*, void*, int);
}

template <class E> struct pe_arr { void* heap; E* arr; int n; };

template <class E, void (*D)(void*)> static inline int pe_release(pe_arr<E>* a) {
    void* heap = a->heap;
    if (heap) {
        E* p = a->arr;
        if (p) {
            for (int i = 0; i < a->n; i++) {
                D(p);
                p++;
            }
            fn_00bccc40(heap, a->arr, 1);
            a->arr = 0;
            a->n = 0;
            return 1;
        }
    }
    return 0;
}

struct pe_00c4989c { char b[1288]; };
struct pe_00c49a30 { char b[1224]; };

extern "C" {
int fn_00c4989c(pe_arr<pe_00c4989c>* a) { return pe_release<pe_00c4989c, fn_00c49810>(a); }
int fn_00c49a30(pe_arr<pe_00c49a30>* a) { return pe_release<pe_00c49a30, fn_00c499a4>(a); }
}
