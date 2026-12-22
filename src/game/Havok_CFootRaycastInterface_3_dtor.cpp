#include "wkc2.h"

extern "C" void fn_00bc3c50(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0;
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpListener {
    virtual ~hkpListener() {}
    virtual void callback(void* e) = 0;
    virtual void __key_listener();   // out of line elsewhere: the vtable is not emitted here
};
struct unk_00bdd1b0_a0 : hkReferencedObject, hkpListener {
    virtual void __key();   // first: the key function, so the vtable is not emitted here
    virtual ~unk_00bdd1b0_a0();
    virtual void callback(void* e);
    void operator delete(void* p) {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00bc3c50(tls_00bdd1b0_0.f_0, p, b->m_memSizeAndFlags, 21);
    }
};
unk_00bdd1b0_a0::~unk_00bdd1b0_a0() {}
