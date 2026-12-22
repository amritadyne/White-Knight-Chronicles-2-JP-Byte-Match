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
struct hkpVehicleDriverInput : hkReferencedObject {
    virtual void calcDriverInput() const = 0;
    virtual void k0();
};
struct hkpVehicleDefaultAnalogDriverInput : hkpVehicleDriverInput {
    float m_slopeChangePointX;
    float m_initialSlope;
    float m_deadZone;
    bool m_autoReverse;
    hkpVehicleDefaultAnalogDriverInput();
    virtual void calcDriverInput() const;
};
hkpVehicleDefaultAnalogDriverInput::hkpVehicleDefaultAnalogDriverInput()
    : m_slopeChangePointX(0.0f), m_initialSlope(0.0f), m_deadZone(0.0f), m_autoReverse(false)
{
}
