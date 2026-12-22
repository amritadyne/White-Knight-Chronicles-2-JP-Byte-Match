#include "wkc2.h"

extern "C" {

int fn_00c8701c(void*, void*);
void* fn_00c92978(void*);
void fn_00cf8550(void*, int);
struct reg { char pad_0[12]; void** m_classes; int m_version; u32 m_ready; };
void* fn_00cf208c(reg* a0, void* a1) {
    if (!a0->m_ready) {
        fn_00cf8550(a0->m_classes, a0->m_version);
        a0->m_ready = 1;
    }
    for (int i = 0; a0->m_classes[i] != 0; i++) {
        if (fn_00c8701c(a1, fn_00c92978(a0->m_classes[i])) == 0) {
            return a0->m_classes[i];
        }
    }
    return 0;
}

}
