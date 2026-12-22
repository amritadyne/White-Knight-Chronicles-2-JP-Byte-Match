#include "wkc2.h"
struct hkFinishLoadedObjectFlag {  int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject { hkBaseObject() {} virtual void k(); virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 m_memSizeAndFlags, m_referenceCount; hkReferencedObject(hkFinishLoadedObjectFlag f) {} virtual ~hkReferencedObject() {} };
struct hkpShape : hkReferencedObject { u32 m_userData; int m_type; hkpShape(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) { if (f.m_finishing) m_type = 0; } virtual void k(); };
struct S : hkpShape {  S(hkFinishLoadedObjectFlag f) : hkpShape(f) { m_type = 26; }  };
struct C : S { float r; C(hkFinishLoadedObjectFlag f) : S(f) { m_type = 17; } virtual void k(); };
struct M { M() {} virtual void m(); virtual ~M() {} void* m_childShape; };
struct B : C { M m_c; B(hkFinishLoadedObjectFlag f) : C(f), m_c(M()) {} };
struct R_00d8ce1c : B { R_00d8ce1c(hkFinishLoadedObjectFlag f) : B(f) { m_type = 12; } virtual void k(); };
extern "C" void fn_00d8ce1c(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) R_00d8ce1c(f);
}
struct R_00d8d94c : B { R_00d8d94c(hkFinishLoadedObjectFlag f) : B(f) { m_type = 11; } virtual void k(); };
extern "C" void fn_00d8d94c(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) R_00d8d94c(f);
}
