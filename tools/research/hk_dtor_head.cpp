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
struct hkStreamReaderMid : hkStreamReader {
    virtual ~hkStreamReaderMid() {}
    virtual void mid();
};
struct unk_00ca4b54 : hkStreamReaderMid {
    int m_x;
    hkStreamReader* m_stream;
    virtual ~unk_00ca4b54();
};
unk_00ca4b54::~unk_00ca4b54()
{
    if (m_stream) m_stream->removeReference();
}
// as ._ZN12unk_00ca4b54D2Ev 00ca4b54
// as ._ZN12unk_00ca4b54D1Ev 00ca4bb8
