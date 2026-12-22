#include "wkc2.h"

struct hkFinishLoadedObjectFlag { int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
struct hkpCollidableCollidableFilter {
    virtual ~hkpCollidableCollidableFilter() {}
    virtual void ifn();
};
struct hkpRejectChassisListener : hkReferencedObject, hkpCollidableCollidableFilter {
    hkpRejectChassisListener(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void d0();
    virtual void d1();
};
struct hkpVehicleWheelCollide : hkReferencedObject {
    bool m_alreadyUsed;
    u8 m_type;
    hkpVehicleWheelCollide(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) { if (f.m_finishing) m_type = 0; }
    virtual void wc0();
};
struct hkpVehicleLinearCastWheelCollide_fin : hkpVehicleWheelCollide {
    u8 pad[16];
    hkpRejectChassisListener m_rejectChassisListener;
    hkpVehicleLinearCastWheelCollide_fin(hkFinishLoadedObjectFlag f) : hkpVehicleWheelCollide(f), m_rejectChassisListener(f) { if (f.m_finishing) m_type = 2; }
    virtual void wc1();
};
void finishLoadedObject_00f46c20(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpVehicleLinearCastWheelCollide_fin(f);
}
