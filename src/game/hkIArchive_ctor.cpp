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
    void removeReference() const __asm__("fn_00c922e8");
};
struct hkStreamReader : hkReferencedObject {};
struct hkFileSystem : hkReferencedObject {
    virtual hkStreamReader* openReader(const char* name);
    static hkFileSystem* s_instance __asm__("g_00c9bda0_0");
    static hkFileSystem& getInstance() { return *s_instance; }
};
struct hkIArchive : hkReferencedObject {
    hkStreamReader* m_streamReader;
    hkBool m_byteSwap;
    hkIArchive(const char* filename, hkBool byteswap);
    virtual ~hkIArchive();
};
hkIArchive::hkIArchive(const char* filename, hkBool byteswap)
    : m_byteSwap(byteswap)
{
    m_streamReader = hkFileSystem::getInstance().openReader(filename);
}
hkIArchive::~hkIArchive()
{
    if (m_streamReader) m_streamReader->removeReference();
}
