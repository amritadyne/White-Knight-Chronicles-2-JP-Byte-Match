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
struct hkBool {
    char m_bool;
    operator bool() const { return m_bool != 0; }
};
namespace hkString { void memSet(void* dst, const int c, int n) __asm__("fn_00c86b30"); }
struct hkStreamWriter : hkReferencedObject {
    virtual int write(const void* buf, int nbytes) = 0;
    virtual void k0();
};
void* hkFopen(const char* name, const char* mode) __asm__("fn_00bcc110");
struct hkStdioStreamWriter : hkStreamWriter {
    void* m_handle;
    hkBool m_owns;
    hkStdioStreamWriter(const char* fname);
    virtual int write(const void* buf, int nbytes);
};
hkStdioStreamWriter::hkStdioStreamWriter(const char* fname)
{
    m_handle = 0;
    m_owns.m_bool = true;
    if (fname) m_handle = hkFopen(fname, "wb");
}
