#include "wkc2.h"
struct S_00c63b50 { int pad[12 / 4]; const u16* m_tab; };
extern "C" char* fn_00c63b50(S_00c63b50* self, u8* a, u8* b)
{
    for (; a != b; ++a) *a = (u8)self->m_tab[*a];
    return (char*)b;
}
struct S_00c63ba0 { int pad[16 / 4]; const u16* m_tab; };
extern "C" char* fn_00c63ba0(S_00c63ba0* self, u8* a, u8* b)
{
    for (; a != b; ++a) *a = (u8)self->m_tab[*a];
    return (char*)b;
}
