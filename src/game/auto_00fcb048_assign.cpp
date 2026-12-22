#include "wkc2.h"

extern "C" {
void fn_01057194(void* mem, void* p, int numBytes, int cls);
void* fn_01057264(void* mem, int numBytes, int cls);
void fn_01057484(void* dst, const void* src, int numWords);
}
struct tlsr { void* f_0; };
extern __thread tlsr tls_00fce400_0;
struct unk_00fce400_a0 {
    u32* m_data;
    int m_x;
    int m_n;
    int getNumWords() const { return 3 * m_n + 3; }
    unk_00fce400_a0& operator=(const unk_00fce400_a0& o);
};
unk_00fce400_a0& unk_00fce400_a0::operator=(const unk_00fce400_a0& o)
{
    fn_01057194(tls_00fce400_0.f_0, m_data, getNumWords() * 4, 24);
    m_x = o.m_x;
    m_n = o.m_n;
    m_data = (u32*)fn_01057264(tls_00fce400_0.f_0, getNumWords() * 4, 24);
    fn_01057484(m_data, o.m_data, getNumWords());
    return *this;
}
