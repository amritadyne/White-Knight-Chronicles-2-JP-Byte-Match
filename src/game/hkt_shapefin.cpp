#include "wkc2.h"
struct hkFinishLoadedObjectFlag {  int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject { hkBaseObject() {} virtual void k(); virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 m_memSizeAndFlags, m_referenceCount; hkReferencedObject(hkFinishLoadedObjectFlag f) {} virtual ~hkReferencedObject() {} virtual void k(); };
struct hkpShape : hkReferencedObject { u32 m_userData; int m_type;  hkpShape(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) { if (f.m_finishing) m_type = 0; } virtual void k(); };
struct hkpSphereRepShape : hkpShape { hkpSphereRepShape(hkFinishLoadedObjectFlag f) : hkpShape(f) { m_type = 26; } virtual void k(); };
struct hkpConvexShape : hkpSphereRepShape { float m_radius; hkpConvexShape(hkFinishLoadedObjectFlag f) : hkpSphereRepShape(f) { m_type = 17; } virtual void k(); };
typedef hkpConvexShape Mid;
struct hkpShape_00d93924 : Mid { hkpShape_00d93924(hkFinishLoadedObjectFlag f) : Mid(f) { m_type = 1; } virtual void k(); };
extern "C" void fn_00d93924(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpShape_00d93924(f);
}
struct hkpShape_00d953e8 : Mid { hkpShape_00d953e8(hkFinishLoadedObjectFlag f) : Mid(f) { m_type = 3; } virtual void k(); };
extern "C" void fn_00d953e8(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpShape_00d953e8(f);
}
struct hkpShape_00d8af14 : Mid { hkpShape_00d8af14(hkFinishLoadedObjectFlag f) : Mid(f) { m_type = 4; } virtual void k(); };
extern "C" void fn_00d8af14(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpShape_00d8af14(f);
}
struct hkpShape_00d8bcd8 : Mid { hkpShape_00d8bcd8(hkFinishLoadedObjectFlag f) : Mid(f) { m_type = 5; } virtual void k(); };
extern "C" void fn_00d8bcd8(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpShape_00d8bcd8(f);
}
