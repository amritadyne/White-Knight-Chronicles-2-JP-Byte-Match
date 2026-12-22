#include "wkc2.h"
struct hkMemory {
    virtual void* alignedAllocate(int alignment, int nbytes, int cls);
};
struct tlsm { hkMemory* f_0; };
extern __thread tlsm tls_00ca3be0_0;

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
    void addReference() const __asm__("fn_00c91ca4");
};
struct hkStreamReader : hkReferencedObject {
    virtual int read(void* buf, int nbytes) = 0;
    virtual void k0();
};
struct hkBufferedStreamReader : hkStreamReader {
    struct Buffer {
        char* begin;
        int current;
        int size;
        int capacity;
        int markPos;
        int markLimit;
        Buffer(int cap)
            : begin((char*)tls_00ca3be0_0.f_0->alignedAllocate(64, cap, 27)), current(0), size(0), capacity(cap), markPos(-1), markLimit(-1)
        {
        }
    };
    hkStreamReader* m_stream;
    Buffer m_buf;
    hkBufferedStreamReader(hkStreamReader* s, int bufSize);
    virtual int read(void* buf, int nbytes);
};
hkBufferedStreamReader::hkBufferedStreamReader(hkStreamReader* s, int bufSize)
    : m_stream(s), m_buf(bufSize)
{
    m_stream->addReference();
}
