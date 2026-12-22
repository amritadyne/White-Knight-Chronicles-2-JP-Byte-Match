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
struct hkStreamWriter : hkReferencedObject {
    void removeReference() const __asm__("fn_00c9151c");
};
struct hkFileSystem : hkReferencedObject {
    virtual hkStreamReader* openReader(const char* name);
    virtual hkStreamWriter* openWriter(const char* name);
    static hkFileSystem* s_instance __asm__("g_00c9bda0_0");
    static hkFileSystem& getInstance() { return *s_instance; }
};
struct hkIstream : hkReferencedObject {
    hkStreamReader* m_streamReader;
    hkIstream(const char* filename);
    virtual ~hkIstream();
};
hkIstream::hkIstream(const char* filename)
{
    m_streamReader = hkFileSystem::getInstance().openReader(filename);
}
hkIstream::~hkIstream()
{
    if (m_streamReader) m_streamReader->removeReference();
}
struct hkOArchive : hkReferencedObject {
    hkStreamWriter* m_writer;
    hkBool m_byteSwap;
    hkOArchive(const char* filename, hkBool byteswap);
    virtual ~hkOArchive();   // out of line elsewhere
};
hkOArchive::hkOArchive(const char* filename, hkBool byteswap)
    : m_byteSwap(byteswap)
{
    m_writer = hkFileSystem::getInstance().openWriter(filename);
}
struct hkOstream : hkReferencedObject {
    hkStreamWriter* m_writer;
    hkOstream(const char* filename);
    virtual ~hkOstream();
};
hkOstream::hkOstream(const char* filename)
{
    m_writer = hkFileSystem::getInstance().openWriter(filename);
}
hkOstream::~hkOstream()
{
    if (m_writer) m_writer->removeReference();
}
