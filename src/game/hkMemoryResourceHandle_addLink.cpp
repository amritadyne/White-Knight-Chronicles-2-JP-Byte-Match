#include "wkc2.h"
char* hkString_strDup(const char* s) __asm__("fn_00c87a30");
namespace hkArrayUtil { void _reserveMore(void* array, int sizeElem) __asm__("fn_00c86620"); }
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff };
    int getCapacity() const { return m_capacityAndFlags & CAPACITY_MASK; }
    T& expandOne()
    {
        if (m_size == getCapacity()) hkArrayUtil::_reserveMore(this, sizeof(T));
        return m_data[m_size++];
    }
};
struct hkMemoryResourceHandle_ExternalLink {
    char* m_memberName;
    char* m_externalId;
    u8 m_8;
    u8 m_9;
};
struct hkMemoryResourceHandle_a {
    u8 pad[24];
    hkArray<hkMemoryResourceHandle_ExternalLink> m_references;
    void addExternalLink(const char* memberName, const char* externalId);
};
void hkMemoryResourceHandle_a::addExternalLink(const char* memberName, const char* externalId)
{
    hkMemoryResourceHandle_ExternalLink& l = m_references.expandOne();
    l.m_memberName = hkString_strDup(memberName);
    l.m_externalId = hkString_strDup(externalId);
    l.m_8 = true;
    l.m_9 = true;
}
