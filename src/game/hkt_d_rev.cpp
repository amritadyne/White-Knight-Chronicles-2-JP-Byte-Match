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
struct E_00ef5f00 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void k(void* p); };
struct AR_00ef5f00 { E_00ef5f00** d; int n; int cap; E_00ef5f00* at(int i) const { return d[i]; } E_00ef5f00*& op(int i) { return d[i]; } int getSize() const { return n; } };
struct S_00ef5f00 { char p[128]; AR_00ef5f00 a; };
extern "C" void fn_00ef5f00(S_00ef5f00* s, void* x) { AR_00ef5f00& a = s->a; int n = a.getSize(); int i = 0; while (i < n) { i++; a.d[n - i]->k(x); } }
struct E_00ef5fb0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3();  virtual void k(void* p); };
struct AR_00ef5fb0 { E_00ef5fb0** d; int n; int cap; E_00ef5fb0* at(int i) const { return d[i]; } E_00ef5fb0*& op(int i) { return d[i]; } int getSize() const { return n; } };
struct S_00ef5fb0 { char p[128]; AR_00ef5fb0 a; };
extern "C" void fn_00ef5fb0(S_00ef5fb0* s, void* x) { AR_00ef5fb0& a = s->a; int n = a.getSize(); int i = 0; while (i < n) { i++; a.d[n - i]->k(x); } }
