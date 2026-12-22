#include "wkc2.h"
struct hkThreadMemory {
    void* allocateChunk(int nbytes, int cls) __asm__("fn_00c8fe78");
};
struct tlsm { hkThreadMemory* f_0; };
extern __thread tlsm tls_00ca42c4_0;
namespace hkString { void memCpy(void* dst, const void* src, int n) __asm__("fn_00c86d2c"); }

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
struct hkStreamReader : hkReferencedObject {
    virtual int read(void* buf, int nbytes) = 0;
    virtual void k0();
};
struct hkMemoryStreamReader : hkStreamReader {
    enum MemoryType { MEMORY_COPY, MEMORY_TAKE, MEMORY_INPLACE };
    char* m_buf;
    int m_bufCurrent;
    int m_bufSize;
    int m_markPos;
    MemoryType m_memType;
    hkMemoryStreamReader(const void* mem, int memSize, MemoryType mt);
    virtual int read(void* buf, int nbytes);
};
hkMemoryStreamReader::hkMemoryStreamReader(const void* mem, int memSize, MemoryType mt)
    : m_bufCurrent(0), m_bufSize(memSize), m_markPos(-1), m_memType(mt)
{
    if (mt == MEMORY_COPY) {
        m_buf = (char*)tls_00ca42c4_0.f_0->allocateChunk(memSize, 27);
        hkString::memCpy(m_buf, mem, memSize);
    } else {
        m_buf = (char*)mem;
    }
}
