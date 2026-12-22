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
struct TM2 { void dealloc(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeChunk(void* p, int n, int c) __asm__("fn_00c90708"); };
#define TMI ((TM2*)hkThreadMemory__s_threadMemoryInstance)
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
extern "C" void fn_00c8f930(void* mem, void* p, int n, int cls); extern "C" void* fn_00c8f588(void* mem, int n, int cls); extern "C" void fn_00c90708(void* mem, void* p);

extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_cap;
  hkArray() : m_data(0), m_size(0), m_cap(0x80000000) {}
  hkArray(T* p, int n, int c) : m_data(p), m_size(n), m_cap(c | 0x80000000) {}
  ~hkArray() { if ((m_cap & 0x80000000) == 0) fn_00c8f930(tls_r.f_0, m_data, (m_cap & 0x3fffffff) * sizeof(T), 24); }
  void pushBack(const T& t) { if (m_size == (m_cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  T& expandOne() { if (m_size == (m_cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T* p = m_data + m_size; m_size++; return *p; } };
template <class T, int N> struct hkInplaceArray : hkArray<T> { T m_st[N]; hkInplaceArray() : hkArray<T>(m_st, 0, N) {} };
struct hkCS { int x[3]; hkCS(); ~hkCS(); };
extern "C" void fn_00cb8350(void* s); extern "C" void fn_00cb8e40(void* s);

struct RO : hkReferencedObject { void addReference() const __asm__("fn_00c91ca4"); };
typedef __vector float V4;
struct X_00f01ff8 { int x; };
struct HB_00f01ff8 { char b; HB_00f01ff8(bool x) { b = x; } HB_00f01ff8(const HB_00f01ff8& o) { b = o.b; } operator bool() const { return b != 0; } };
struct HC_00f01ff8 { char b; HC_00f01ff8() {} HC_00f01ff8(bool x) { b = x; } operator bool() const { return b != 0; } };
struct F_00f01ff8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();  virtual HB_00f01ff8 k(const X_00f01ff8& a0, const X_00f01ff8& a1, const X_00f01ff8& a2, const X_00f01ff8& a3, const X_00f01ff8& a4, const X_00f01ff8& a5, const X_00f01ff8& a6); };
struct S_00f01ff8 { char p[60]; F_00f01ff8* f; };
extern "C" HC_00f01ff8 fn_00f01ff8(S_00f01ff8* s, const X_00f01ff8& a0, const X_00f01ff8& a1, const X_00f01ff8& a2, const X_00f01ff8& a3, const X_00f01ff8& a4, const X_00f01ff8& a5, const X_00f01ff8& a6) { return s->f ? (bool)s->f->k(a0, a1, a2, a3, a4, a5, a6) : true; }
struct X_00f29360 { int x; };
struct HB_00f29360 { char b; HB_00f29360(bool x) { b = x; } HB_00f29360(const HB_00f29360& o) { b = o.b; } operator bool() const { return b != 0; } };
struct HC_00f29360 { char b; HC_00f29360() {} HC_00f29360(bool x) { b = x; } operator bool() const { return b != 0; } };
struct F_00f29360 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();  virtual HB_00f29360 k(const X_00f29360& a0, const X_00f29360& a1, const X_00f29360& a2, const X_00f29360& a3, const X_00f29360& a4, const X_00f29360& a5, const X_00f29360& a6); };
struct S_00f29360 { char p[52]; F_00f29360* f; };
extern "C" HC_00f29360 fn_00f29360(S_00f29360* s, const X_00f29360& a0, const X_00f29360& a1, const X_00f29360& a2, const X_00f29360& a3, const X_00f29360& a4, const X_00f29360& a5, const X_00f29360& a6) { return s->f ? (bool)s->f->k(a0, a1, a2, a3, a4, a5, a6) : true; }
