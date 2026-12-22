#include "wkc2.h"

extern "C" {

int fn_00c8701c(u32, void*);
struct ent { u32 name; char rest[16]; };
struct obj { char pad_0[16]; ent* data; int size; };
ent* fn_00c93758(obj* a0, void* a1) {
    for (int i = 0; i < a0->size; i++) {
        ent* e = &a0->data[i];
        if (fn_00c8701c(e->name, a1) == 0) {
            return e;
        }
    }
    return 0;
}

}
