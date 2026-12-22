#include "wkc2.h"

struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
};
template <class T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
    ~hkArray();
};
struct hkpVehicleBrake : hkReferencedObject {
    virtual void calcBreakingInfo() = 0;
    virtual void k0();
};
struct hkpVehicleDefaultBrake : hkpVehicleBrake {
    struct WheelBrakingProperties;
    hkArray<WheelBrakingProperties> m_wheelBrakingProperties;
    float m_wheelsMinTimeToBlock;
    hkpVehicleDefaultBrake();
    virtual void calcBreakingInfo();
};
hkpVehicleDefaultBrake::hkpVehicleDefaultBrake()
    : m_wheelsMinTimeToBlock(0.0f)
{
}
