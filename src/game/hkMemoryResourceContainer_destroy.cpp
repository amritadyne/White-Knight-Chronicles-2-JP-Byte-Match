#include "wkc2.h"
struct hkRefObj_rc { void removeReference() const __asm__("fn_00c922e8"); };
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    int getSize() const { return m_size; }
    int indexOf(const T& t) const
    {
        for (int i = 0; i < m_size; ++i)
        {
            if (m_data[i] == t) return i;
        }
        return -1;
    }
    void removeAt(int index)
    {
        m_size--;
        m_data[index] = m_data[m_size];
    }
};
struct hkMemoryResourceContainer_r {
    u8 pad[32];
    hkArray<hkRefObj_rc*> m_children;
    void destroyContainer(hkRefObj_rc* c);
};
void hkMemoryResourceContainer_r::destroyContainer(hkRefObj_rc* c)
{
    int index = m_children.indexOf(c);
    if (index > -1) m_children.removeAt(index);
    c->removeReference();
}
