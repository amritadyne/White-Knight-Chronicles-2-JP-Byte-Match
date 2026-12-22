#include "wkc2.h"

extern "C" void fn_01057194(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00e4df4c_0;
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpListener {
    virtual ~hkpListener() {}
    virtual void callback(void* e) = 0;
    virtual void __key_listener();   // out of line elsewhere: the vtable is not emitted here
};
struct hkpWorld;
struct hkpEntityEntityBroadPhaseListener : hkReferencedObject, hkpListener {
    hkpWorld* m_world;
    hkpEntityEntityBroadPhaseListener(hkpWorld* world);
    virtual void __key();   // first: the key function, so the vtable is not emitted here
    virtual ~hkpEntityEntityBroadPhaseListener();
    virtual void callback(void* e);
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_01057194(tls_00e4df4c_0.f_0, p, b->m_memSizeAndFlags, 4);
    }
};
hkpEntityEntityBroadPhaseListener::hkpEntityEntityBroadPhaseListener(hkpWorld* world)
    : m_world(world)
{
}
hkpEntityEntityBroadPhaseListener::~hkpEntityEntityBroadPhaseListener() {}
