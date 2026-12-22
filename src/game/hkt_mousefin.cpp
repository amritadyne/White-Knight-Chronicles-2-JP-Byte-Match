#include "wkc2.h"
struct hkFinishLoadedObjectFlag { int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject { hkBaseObject() {} virtual void k(); virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 m_memSizeAndFlags, m_referenceCount; hkReferencedObject(hkFinishLoadedObjectFlag f) {} virtual ~hkReferencedObject() {} };
struct hkArray { void* m_data; int m_size; int m_cap; hkArray() : m_data(0), m_size(0), m_cap(0x80000000) {} };
struct A1 : hkReferencedObject { A1(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {} virtual void k(); };
struct A2 : A1 { A2(hkFinishLoadedObjectFlag f) : A1(f) {} virtual void k(); };
struct R_00ef5888 : A2 { char pad[76]; hkArray m_a; R_00ef5888(hkFinishLoadedObjectFlag f) : A2(f) {} virtual void k(); };
extern "C" void fn_00ef5888(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) R_00ef5888(f);
}
