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
struct hkpVehicleTransmission : hkReferencedObject {
    virtual void calcTransmission() = 0;
    virtual void k0();
};
struct hkpVehicleDefaultTransmission : hkpVehicleTransmission {
    float m_downshiftRPM;
    float m_upshiftRPM;
    float m_primaryTransmissionRatio;
    float m_clutchDelayTime;
    float m_reverseGearRatio;
    hkArray<float> m_gearsRatio;
    hkArray<float> m_wheelsTorqueRatio;
    hkpVehicleDefaultTransmission();
    virtual void calcTransmission();
};
hkpVehicleDefaultTransmission::hkpVehicleDefaultTransmission()
{
    m_downshiftRPM = 0.0f;
    m_upshiftRPM = 0.0f;
    m_primaryTransmissionRatio = 0.0f;
    m_clutchDelayTime = 0.0f;
    m_reverseGearRatio = 0.0f;
}
