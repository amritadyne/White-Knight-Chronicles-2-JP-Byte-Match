#include "wkc2.h"

extern "C" void fn_01057194(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00f99f40_0;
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
            fn_01057194(tls_00f99f40_0.f_0, m_data, getCapacity() * sizeof(T), 24);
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
};
struct hkaAnimationControl;
struct hkaAnimationControlListener {
    virtual void controlDeletedCallback(hkaAnimationControl* control) = 0;
};
struct hkaAnimationControl : hkReferencedObject {
    float m_localTime;
    float m_weight;
    hkArray<u8> m_transformTrackWeights;
    hkArray<u8> m_floatTrackWeights;
    void* m_binding;
    hkArray<hkaAnimationControlListener*> m_listeners;
    virtual ~hkaAnimationControl();
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_01057194(tls_00f99f40_0.f_0, p, b->m_memSizeAndFlags, 60);
    }
};
hkaAnimationControl::~hkaAnimationControl()
{
    for (int i = 0; i < m_listeners.getSize(); i++)
        m_listeners[i]->controlDeletedCallback(this);
}
