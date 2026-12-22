#include "wkc2.h"
struct hkFinishLoadedObjectFlag {  int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject { hkBaseObject() {} virtual void k(); virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 m_memSizeAndFlags, m_referenceCount; hkReferencedObject(hkFinishLoadedObjectFlag f) {} virtual ~hkReferencedObject() {} };
struct hkpShape : hkReferencedObject { u32 m_userData; int m_type; hkpShape(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) { if (f.m_finishing) m_type = 0; } virtual void k(); };
struct S : hkpShape { S(hkFinishLoadedObjectFlag f) : hkpShape(f) { m_type = 26; } virtual void k(); };
typedef S B;
struct R_00d96dd0 : B { float z; R_00d96dd0(hkFinishLoadedObjectFlag f) : B(f) { m_type = 21; } virtual void k(); };
extern "C" void fn_00d96dd0(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) R_00d96dd0(f);
}
