// for: fdc588 fdc838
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
//BODY
// as ._ZN10B_@AC1Ev @A
struct K_@A { virtual void k(); virtual ~K_@A(); };
struct M_@A : hkReferencedObject, K_@A { M_@A() {} virtual ~M_@A(); virtual void a(); virtual void b(); virtual void c(); };
struct E_@A { int a[8]; void set(int p) { @{a[7] = p;@|@} for (int j = 0; j < @{7@|8@}; j++) a[j] = p; } void s3(int p) { a[0] = a[1] = a[2] = a[3] = a[4] = a[5] = a[6] = a[7] = p; } void s4(int p) { a[6] = p; a[5] = p; a[4] = p; a[3] = p; a[2] = p; a[1] = p; a[0] = p; a[7] = p; } void s2(int p) { a[7] = p; a[0] = p; a[1] = p; a[2] = p; a[3] = p; a[4] = p; a[5] = p; a[6] = p; } };
struct B_@A { E_@A s[8]; M_@A m_256; B_@A(); };
B_@A::B_@A() { @{K_@A* p = &m_256; for (int i = 0; i < 256; i += 32) ((E_@A*)@{(i + (int)this)@|(i + (char*)this)@})->@{s2@|s3@|s4@}((int)p);@}  }
