#include "wkc2.h"

struct hkBool {
    char m_bool;
    hkBool(bool b) { m_bool = b; }
};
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
struct hkStructureLayout {
    struct LayoutRules {
        u8 m_bytesInPointer;
        u8 m_littleEndian;
        u8 m_reusePaddingOptimization;
        u8 m_emptyBaseClassOptimization;
    };
};
struct hkObjectCopier : hkReferencedObject {
    hkStructureLayout::LayoutRules m_layoutIn;
    hkStructureLayout::LayoutRules m_layoutOut;
    int m_flags;
    hkBool m_byteSwap;
    hkObjectCopier(const hkStructureLayout::LayoutRules& layoutIn, const hkStructureLayout::LayoutRules& layoutOut, int flags);
    virtual ~hkObjectCopier();
};
hkObjectCopier::hkObjectCopier(const hkStructureLayout::LayoutRules& layoutIn, const hkStructureLayout::LayoutRules& layoutOut, int flags)
    : m_layoutIn(layoutIn), m_layoutOut(layoutOut), m_flags(flags),
      m_byteSwap(m_layoutIn.m_littleEndian != m_layoutOut.m_littleEndian)
{
}
