#include "wkc2.h"
struct hkFinishLoadedObjectFlag { int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject { hkBaseObject() {} virtual void k(); virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 m_memSizeAndFlags, m_referenceCount; hkReferencedObject(hkFinishLoadedObjectFlag f) {} virtual ~hkReferencedObject() {} };
struct hkArray { void* m_data; u16 m_size; u16 m_cap; hkArray() : m_data(0), m_size(0), m_cap(0x8000) {} };
struct A1 : hkReferencedObject { char pad[32 - 8]; hkArray m_a; void* m_p; int m_s[2]; int m_t; A1(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) { m_t = -16; } virtual void k(); };
struct R_00dee6e0 : A1 { R_00dee6e0(hkFinishLoadedObjectFlag f) : A1(f) {} virtual void k(); };
extern "C" void fn_00dee6e0(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) R_00dee6e0(f);
}
