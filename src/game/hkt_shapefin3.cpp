#include "wkc2.h"
struct hkFinishLoadedObjectFlag {  int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject { hkBaseObject() {} virtual void k(); virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 m_memSizeAndFlags, m_referenceCount; hkReferencedObject(hkFinishLoadedObjectFlag f) {} virtual ~hkReferencedObject() {} virtual void k(); };
struct hkpShape : hkReferencedObject { u32 m_userData; int m_type;  hkpShape(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) { if (f.m_finishing) m_type = 0; } virtual void k(); };
struct hkpSphereRepShape : hkpShape { hkpSphereRepShape(hkFinishLoadedObjectFlag f) : hkpShape(f) { m_type = 26; } virtual void k(); };
struct hkpConvexShape : hkpSphereRepShape { float m_radius; hkpConvexShape(hkFinishLoadedObjectFlag f) : hkpSphereRepShape(f) { m_type = 17; } virtual void k(); };
typedef hkpConvexShape Mid;
struct hkpShapeContainer { virtual void m(); virtual ~hkpShapeContainer() {} };
struct hkpShape_00d9eae4 : Mid, hkpShapeContainer { virtual void m(); virtual void V0(); virtual void V1();virtual void V2();virtual void V3();virtual void V4();virtual void V5();virtual void V6();virtual void V7();virtual void V8();virtual void V9();virtual void V10();virtual void V11();virtual void V12();virtual void V13();virtual void V14();virtual void V15();virtual void V16(); virtual void V17();virtual void V18();virtual void V19(); hkpShape_00d9eae4(hkFinishLoadedObjectFlag f) : Mid(f) { m_type = 22; } virtual void k(); };
extern "C" void fn_00d9eae4(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpShape_00d9eae4(f);
}
