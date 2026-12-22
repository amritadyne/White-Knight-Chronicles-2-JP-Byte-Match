#include "wkc2.h"
struct hkThreadMemory_r { void deallocate(void* p) __asm__("fn_00c90708"); };
struct tlsr { hkThreadMemory_r* f_0; };
extern __thread tlsr tls_00d132f0_0;
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    int getSize() const { return m_size; }
    T& operator[](int i) { return m_data[i]; }
    void clear() { m_size = 0; }
};
struct hkMemoryResourceHandle_ExternalLink {
    char* m_memberName;
    char* m_externalId;
    u8 m_ownsExternalId;
    u8 m_ownsMemberName;
};
struct hkMemoryResourceHandle_c {
    u8 pad[24];
    hkArray<hkMemoryResourceHandle_ExternalLink> m_references;
    void clearExternalLinks();
};
void hkMemoryResourceHandle_c::clearExternalLinks()
{
    for (int i = 0; i < m_references.getSize(); i++)
    {
        hkMemoryResourceHandle_ExternalLink& l = m_references[i];
        if (l.m_ownsExternalId) tls_00d132f0_0.f_0->deallocate(l.m_externalId);
        if (l.m_ownsMemberName) tls_00d132f0_0.f_0->deallocate(l.m_memberName);
    }
    m_references.clear();
}
