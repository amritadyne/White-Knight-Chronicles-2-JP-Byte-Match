#include "wkc2.h"

extern "C" {

void* fn_00b90ec8(void*, const void*, unsigned int);
int fn_01057194(u32, void*, int, int);
void* fn_01057264(u32, int, int);
struct tlsr { u32 f_0; };
extern __thread tlsr tls_00fcd50c_0;
struct sarr { char* m_data; u16 m_size; u16 m_cap; };
void fn_00fcd50c(sarr* a0, int a2) {
    int n = a0->m_size ? a0->m_size * 2 : 1;
    char* p = (char*)fn_01057264(tls_00fcd50c_0.f_0, n * a2, 24);
    fn_00b90ec8(p, a0->m_data, a2 * a0->m_size);
    if ((a0->m_cap & 0x8000) == 0) {
        fn_01057194(tls_00fcd50c_0.f_0, a0->m_data, a2 * (a0->m_cap & 0x3fff), 24);
    }
    a0->m_data = p;
    a0->m_cap = n | (a0->m_cap & 0x4000);
}

}
