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
    void removeAtAndCopy(int index)
    {
        m_size--;
        for (int i = index; i < m_size; i++)
        {
            m_data[i] = m_data[i + 1];
        }
    }
    void removeAt(int index)
    {
        m_size--;
        m_data[index] = m_data[m_size];
    }
};
struct hkRefObj_d : hkRefObj_rc {};
struct hkMemoryResourceContainer_rr {
    u8 pad[20];
    hkArray<hkRefObj_d*> m_resourceHandles;
    void destroyResource(hkRefObj_rc* h);
};
void hkMemoryResourceContainer_rr::destroyResource(hkRefObj_rc* h)
{
    int index = m_resourceHandles.indexOf(static_cast<hkRefObj_d*>(h));
    if (index > -1)
    {
        m_resourceHandles.removeAtAndCopy(index);
        h->removeReference();
    }
}
