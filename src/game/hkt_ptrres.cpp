#include "wkc2.h"
extern "C" void* fn_000f3574(int a, u32 n, int al);
extern "C" void fn_000f3500(int a, void* p, u32 n);
extern "C" void* memcpy(void* d, const void* s, unsigned int n);
struct A_00c187a4 { u32 m_cap; u32 m_n; void** m_p; };
extern "C" void fn_00c187a4(A_00c187a4* self, u32 n)
{
    if (self->m_cap > n) return;
    void** p = (void**)fn_000f3574(1, n * 4, 16);
    memcpy(p, self->m_p, self->m_n * 4);
    if (self->m_p) fn_000f3500(1, self->m_p, self->m_cap * 4);
    self->m_p = p;
    self->m_cap = n;
}
struct A_00c424e8 { u32 m_cap; u32 m_n; void** m_p; };
extern "C" void fn_00c424e8(A_00c424e8* self, u32 n)
{
    if (self->m_cap > n) return;
    void** p = (void**)fn_000f3574(1, n * 4, 16);
    memcpy(p, self->m_p, self->m_n * 4);
    if (self->m_p) fn_000f3500(1, self->m_p, self->m_cap * 4);
    self->m_p = p;
    self->m_cap = n;
}
