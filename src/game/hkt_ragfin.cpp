#include "wkc2.h"
struct hkFinishLoadedObjectFlag {  int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject { hkBaseObject() {} virtual void k(); virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 m_memSizeAndFlags, m_referenceCount; hkReferencedObject(hkFinishLoadedObjectFlag f) {} virtual ~hkReferencedObject() {} };
typedef hkReferencedObject S;
struct B : S {  B(hkFinishLoadedObjectFlag f) : S(f) {}  };
struct R_00dedc28 : B { char pad[278 - 8]; u8 m_b; void setA(int b) __asm__("fn_00dec97c"); R_00dedc28(hkFinishLoadedObjectFlag f) : B(f) { if (f.m_finishing) { if (m_b) setA(1); } } virtual void k(); };
extern "C" void fn_00dedc28(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) R_00dedc28(f);
}
struct R_00deee64 : B { char pad[154 - 8]; u8 m_b; void setA(int b) __asm__("fn_00e60794"); R_00deee64(hkFinishLoadedObjectFlag f) : B(f) { if (f.m_finishing) { if (m_b) setA(1); } } virtual void k(); };
extern "C" void fn_00deee64(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) R_00deee64(f);
}
