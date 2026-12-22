#include "wkc2.h"
struct hkMemory {
    virtual void* alignedAllocate(int alignment, int nbytes, int cls);
};
struct tlsm { hkMemory* f_0; };
extern __thread tlsm tls_00ca84bc_0;

struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    void addReference() const __asm__("fn_00c91ca4");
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
    hkBufferedStreamWriter(hkStreamWriter* s, int bufSize);
    virtual int write(const void* buf, int nbytes);
};
hkBufferedStreamWriter::hkBufferedStreamWriter(hkStreamWriter* s, int bufSize)
    : m_stream(s)
{
    m_ownBuffer.m_bool = true;
    if (s) s->addReference();
    m_buf = (char*)tls_00ca84bc_0.f_0->alignedAllocate(64, bufSize, 27);
    m_bufSize = 0;
    m_bufCapacity = bufSize;
}
