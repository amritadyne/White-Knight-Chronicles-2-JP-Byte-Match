#include "wkc2.h"

struct hkBaseObject {
    virtual ~hkBaseObject() {}
    virtual void __first_virtual();   // out of line elsewhere: the vtable is not emitted here
};
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void removeReference() const __asm__("fn_00bcc100");
};
struct hkStreamReader : hkReferencedObject {
    virtual ~hkStreamReader() {}
    virtual int read(void* buf, int nbytes);
};
struct hkSeekableStreamReader : hkStreamReader {
    virtual ~hkSeekableStreamReader() {}
    virtual void mid();
};
struct unk_00ca4b54 : hkSeekableStreamReader {
    int m_x;
    hkStreamReader* m_stream;
    virtual ~unk_00ca4b54();
};
unk_00ca4b54::~unk_00ca4b54()
{
    if (m_stream) m_stream->removeReference();
}
