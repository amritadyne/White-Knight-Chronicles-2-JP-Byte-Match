#include "wkc2.h"

extern "C" {

int fn_00c8701c(u32, void*);
struct ent { u32 key; char val[8]; };
struct arr { ent* data; int size; };
struct obj { char pad_0[12]; arr* m_attrs; };
void* fn_00c942d4(obj* a0, void* a1) {
    arr* a = a0->m_attrs;
    if (a) {
        for (int i = 0; i < a->size; i++) {
            if (fn_00c8701c(a->data[i].key, a1) == 0) {
                return a->data[i].val;
            }
        }
    }
    return 0;
}

}
