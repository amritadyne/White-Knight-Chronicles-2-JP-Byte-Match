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
struct hkStreamWriter : hkReferencedObject {  };
struct R_00ca2408 : hkStreamWriter { void* m_8; int m_12; R_00ca2408(void* p) : m_8(p), m_12(1) {} virtual ~R_00ca2408(); };
struct A_00ca2408 : hkReferencedObject { hkStreamWriter* m_r; A_00ca2408(void* m); virtual ~A_00ca2408(); };
A_00ca2408::A_00ca2408(void* m) { m_r = new R_00ca2408(m); }
struct R_00ca277c : hkStreamWriter { void* m_8; int m_12; R_00ca277c(void* p) : m_8(p), m_12(1) {} virtual ~R_00ca277c(); };
struct A_00ca277c : hkReferencedObject { hkStreamWriter* m_r; A_00ca277c(void* m); virtual ~A_00ca277c(); };
A_00ca277c::A_00ca277c(void* m) { m_r = new R_00ca277c(m); }
