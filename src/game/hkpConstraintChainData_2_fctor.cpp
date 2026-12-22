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
struct hkpConstraintData;
struct hkpBridgeConstraintAtom {
    u16 m_type;
    void* m_buildJacobianFunc;
    hkpConstraintData* m_constraintData;
    void init(hkpConstraintData* data) __asm__("fn_00e551d4");
};
struct hkpConstraintData : hkReferencedObject {
    u32 m_userData;
    hkpConstraintData(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {}
    virtual void getConstraintInfo() const;
};
struct hkpBridgeAtoms {
    hkpBridgeConstraintAtom m_bridgeAtom;
    hkpBridgeAtoms(hkFinishLoadedObjectFlag f)
    {
        if (f.m_finishing) m_bridgeAtom.init(m_bridgeAtom.m_constraintData);
    }
};
struct hkpConstraintChainData : hkpConstraintData {
    hkpConstraintChainData(hkFinishLoadedObjectFlag f) : hkpConstraintData(f) {}
    virtual void ch0();
};
struct cd_00e5f1c4 : hkpConstraintChainData {
    hkpBridgeAtoms m_atoms;
    cd_00e5f1c4(hkFinishLoadedObjectFlag f);
    virtual void own();
};
cd_00e5f1c4::cd_00e5f1c4(hkFinishLoadedObjectFlag f) : hkpConstraintChainData(f), m_atoms(f)
{
    if (f.m_finishing) m_atoms.m_bridgeAtom.init(this);
}
