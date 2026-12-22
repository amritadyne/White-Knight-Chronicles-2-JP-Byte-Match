#include "wkc2.h"

extern "C" {

int fn_00c8701c(u32, void*);
struct ent { u32 name; char rest[20]; };
struct obj { char pad_0[24]; ent* data; int size; };
int fn_00c932d4(obj* a0, void* a1) {
    for (int i = 0; i < a0->size; i++) {
        if (fn_00c8701c(a0->data[i].name, a1) == 0) {
            return i;
        }
    }
    return -1;
}

}
