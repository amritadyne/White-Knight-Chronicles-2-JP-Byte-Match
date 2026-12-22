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
struct R_00ca26cc : hkStreamReader { char pad[20]; R_00ca26cc(void* m, int n, hkBool t); virtual ~R_00ca26cc(); };
struct A_00ca26cc : hkReferencedObject { hkStreamReader* m_r;  A_00ca26cc(void* m, int n, hkBool t); virtual ~A_00ca26cc(); };
A_00ca26cc::A_00ca26cc(void* m, int n, hkBool t)  { m_r = new R_00ca26cc(m, n, t); }
struct R_00ca2940 : hkStreamReader { char pad[20]; R_00ca2940(void* m, int n, hkBool t); virtual ~R_00ca2940(); };
struct A_00ca2940 : hkReferencedObject { hkStreamReader* m_r;  A_00ca2940(void* m, int n, hkBool t); virtual ~A_00ca2940(); };
A_00ca2940::A_00ca2940(void* m, int n, hkBool t)  { m_r = new R_00ca2940(m, n, t); }
