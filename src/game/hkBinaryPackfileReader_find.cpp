#include "wkc2.h"

extern "C" {

int fn_00c8701c(void*, void*);
struct sec { char name[48]; };
struct hdr { char pad_0[20]; int numSections; };
struct rdr { char pad_0[28]; hdr* m_header; sec* m_sections; };
int fn_00cdac78(rdr* a0, void* a1) {
    for (int i = 0; i < a0->m_header->numSections; i++) {
        if (fn_00c8701c(a0->m_sections[i].name, a1) == 0) {
            return i;
        }
    }
    return -1;
}

}
