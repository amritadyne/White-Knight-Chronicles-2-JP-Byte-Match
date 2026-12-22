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
struct hkBufferedStreamWriter : hkStreamWriter {
    hkStreamWriter* m_stream;
    char* m_buf;
    int m_bufSize;
    int m_bufCapacity;
    hkBool m_ownBuffer;
    hkBufferedStreamWriter(void* mem, int memSize, hkBool memoryIsString);
    virtual int write(const void* buf, int nbytes);
};
hkBufferedStreamWriter::hkBufferedStreamWriter(void* mem, int memSize, hkBool memoryIsString)
    : m_stream(0), m_buf(static_cast<char*>(mem)), m_bufSize(0), m_bufCapacity(memoryIsString ? memSize - 1 : memSize)
{
    m_ownBuffer.m_bool = false;
    if (memoryIsString)
        hkString::memSet(mem, 0, memSize);
}
