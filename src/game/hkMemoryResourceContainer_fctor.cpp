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
struct hkResourceContainer : hkResourceBase {
    hkResourceContainer(hkFinishLoadedObjectFlag f) : hkResourceBase(f) {}
    virtual void rc0();
};
struct hkMemoryResourceContainer : hkResourceContainer {
    u8 m_name;
    u8 pad[7];
    hkMemoryResourceContainer* m_parent;
    u8 pad2[12];
    hkArray<hkMemoryResourceContainer*> m_children;
    hkMemoryResourceContainer(hkFinishLoadedObjectFlag f);
    virtual void own();
};
hkMemoryResourceContainer::hkMemoryResourceContainer(hkFinishLoadedObjectFlag f)
    : hkResourceContainer(f), m_children(f)
{
    if (f.m_finishing)
    {
        m_name = 0;
        for (int i = 0; i < m_children.getSize(); i++)
            m_children[i]->m_parent = this;
    }
}
