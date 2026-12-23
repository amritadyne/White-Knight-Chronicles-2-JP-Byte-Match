#include "wkc2.h"
struct hkBool { char m_bool; hkBool(bool b) { m_bool = b; } };
struct hkBaseObject { virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkThreadMemory { virtual void* alignedAllocate(int align, int n, int cls); virtual void alignedFree(void* p); void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
    virtual ~hkReferencedObject() {}
    void* operator new(unsigned int n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(hkThreadMemory__s_threadMemoryInstance->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void operator delete(void* p) {}
    void removeReference() const __asm__("fn_00c922e8");
};
struct hkStreamReader : hkReferencedObject { };
enum Ty { TA, TB, TC };
struct R_00c9bcf8 : hkStreamReader { char pad[20]; R_00c9bcf8(void* m, int n, int t); virtual ~R_00c9bcf8(); };
struct A_00c9bcf8 : hkReferencedObject { hkStreamReader* m_r; hkBool m_bs; A_00c9bcf8(void* m, int n, hkBool b); virtual ~A_00c9bcf8(); };
A_00c9bcf8::A_00c9bcf8(void* m, int n, hkBool b) : m_bs(b) { m_r = new R_00c9bcf8(m, n, 2); }
struct R_00c9bed4 : hkStreamReader { char pad[20]; R_00c9bed4(void* m, int n, int t); virtual ~R_00c9bed4(); };
struct A_00c9bed4 : hkReferencedObject { hkStreamReader* m_r; hkBool m_bs; A_00c9bed4(void* m, int n, hkBool b); virtual ~A_00c9bed4(); };
A_00c9bed4::A_00c9bed4(void* m, int n, hkBool b) : m_bs(b) { m_r = new R_00c9bed4(m, n, 2); }
