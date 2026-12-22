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
struct hkpConstraintMotor : hkReferencedObject {
    s8 m_type;
    hkpConstraintMotor(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void m0();
};
struct hkpLimitedForceConstraintMotor : hkpConstraintMotor {
    float m_minForce;
    float m_maxForce;
    hkpLimitedForceConstraintMotor(hkFinishLoadedObjectFlag f) : hkpConstraintMotor(f) {}
    virtual void m1();
};
static void finishLoadedObjecthkpLimitedForceConstraintMotor(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) hkpLimitedForceConstraintMotor(f);
}
void* keep_00def954 = (void*)finishLoadedObjecthkpLimitedForceConstraintMotor;
// as ._Z48finishLoadedObjecthkpLimitedForceConstraintMotorPvi 00def954
