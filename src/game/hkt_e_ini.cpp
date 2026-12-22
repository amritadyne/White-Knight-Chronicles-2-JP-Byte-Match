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
struct V4f { union { V4 q; float f[4]; float i[4]; }; };
struct S_00f96544 { int m_0, m_4; float m_8; int m_12; char m_16, m_17, m_18, m_19; V4f m_32, m_48; };
extern "C" void fn_00f96544(S_00f96544* s) {
s->m_0 = 0; s->m_4 = 0;
s->m_8 = 0; s->m_12 = 2;
s->m_16 = 0; s->m_17 = 1; s->m_18 = 0; s->m_19 = 0;
{ V4f a; a.i[0] = 0; a.i[1] = 0; a.f[2] = 1.0f; a.i[3] = 0; s->m_32.q = a.q; V4f b; b.f[0] = 1.0f; b.i[1] = 0; b.i[2] = 0; b.i[3] = 0; s->m_48.q = b.q; }
}
struct S_00f965bc { int m_0, m_4; float m_8; int m_12; char m_16, m_17, m_18, m_19; V4f m_32, m_48; };
extern "C" void fn_00f965bc(S_00f965bc* s) {
s->m_0 = 0; s->m_4 = 0;
s->m_8 = 0; s->m_12 = 2;
s->m_16 = 0; s->m_17 = 1; s->m_18 = 0; s->m_19 = 0;
{ V4f a; a.i[0] = 0; a.i[1] = 0; a.f[2] = 1.0f; a.i[3] = 0; s->m_32.q = a.q; V4f b; b.f[0] = 1.0f; b.i[1] = 0; b.i[2] = 0; b.i[3] = 0; s->m_48.q = b.q; }
}
