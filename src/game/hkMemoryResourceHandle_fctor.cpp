#include "wkc2.h"

struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray(hkFinishLoadedObjectFlag) {}
    int getSize() const { return m_size; }
    T& operator[](int i) { return m_data[i]; }
};
struct hkResourceBase : hkReferencedObject {
    hkResourceBase(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void rb0();
};
struct hkResourceHandle : hkResourceBase {
    hkResourceHandle(hkFinishLoadedObjectFlag f) : hkResourceBase(f) {}
    virtual void rh0();
};
struct hkMemoryResourceHandle_ExternalLink {
    const char* m_memberName;
    const char* m_externalId;
    u8 m_8;
    u8 m_9;
};
struct hkMemoryResourceHandle : hkResourceHandle {
    u8 pad[9];
    u8 m_17;
    u8 pad2[6];
    hkArray<hkMemoryResourceHandle_ExternalLink> m_references;
    hkMemoryResourceHandle(hkFinishLoadedObjectFlag f);
    virtual void own();
};
hkMemoryResourceHandle::hkMemoryResourceHandle(hkFinishLoadedObjectFlag f)
    : hkResourceHandle(f), m_references(f)
{
    if (f.m_finishing)
    {
        m_17 = 0;
        for (int i = 0; i < m_references.getSize(); i++)
        {
            hkMemoryResourceHandle_ExternalLink& l = m_references[i];
            l.m_8 = 0;
            l.m_9 = 0;
        }
    }
}
