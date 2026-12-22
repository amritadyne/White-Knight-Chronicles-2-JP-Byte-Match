#include "wkc2.h"

extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00cd9348_0;
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff, DONT_DEALLOCATE_FLAG = 0x80000000 };
    int getSize() const { return m_size; }
    int getCapacity() const { return m_capacityAndFlags & CAPACITY_MASK; }
    T& operator[](int i) { return m_data[i]; }
    ~hkArray() {
        if ((m_capacityAndFlags & DONT_DEALLOCATE_FLAG) == 0)
            fn_00c8f930(tls_00cd9348_0.f_0, m_data, getCapacity() * sizeof(T), 24);
    }
};
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void removeReference() const __asm__("fn_00c922e8");
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00c8f930(tls_00cd9348_0.f_0, p, b->m_memSizeAndFlags, 1);
    }
};
struct hkLocalFrameGroup : hkReferencedObject {};
struct hkLocalFrame : hkReferencedObject {
    virtual ~hkLocalFrame() {}
    virtual void getLocalTransform(void* transformOut) const = 0;
    virtual void __key();   // out of line elsewhere: the vtable is not emitted here
};
struct hkSimpleLocalFrame : hkLocalFrame {
    float m_transform[16] __attribute__((aligned(16)));
    hkArray<hkLocalFrame*> m_children;
    const hkLocalFrame* m_parentFrame;
    const hkLocalFrameGroup* m_group;
    const char* m_name;
    virtual ~hkSimpleLocalFrame();
    virtual void getLocalTransform(void* transformOut) const;
};
hkSimpleLocalFrame::~hkSimpleLocalFrame()
{
    const int numChildren = m_children.getSize();
    for (int i = 0; i < numChildren; i++)
        m_children[i]->removeReference();
    if (m_group)
        m_group->removeReference();
}
