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
struct A_00de2b80 : hkReferencedObject { int m_8, m_12; A_00de2b80() : m_8(0), m_12(8) {} virtual ~A_00de2b80(); };
struct A2_00de2b80 : A_00de2b80 { hkBool m_16; A2_00de2b80() : m_16(true) {} virtual ~A2_00de2b80(); };
struct K_00de2b80 { virtual void k(); };
struct H_00de2b80 : K_00de2b80 { RO* m_4; H_00de2b80(RO* o) : m_4(o) { o->addReference(); } virtual void k(); };
struct B_00de2b80 : A2_00de2b80 { H_00de2b80 m_20; int m_28; char m_32; B_00de2b80(RO* o, char c); virtual ~B_00de2b80(); };
B_00de2b80::B_00de2b80(RO* o, char c) : m_20(o), m_32(c) {}
struct A_00de2c14 : hkReferencedObject { int m_8, m_12; A_00de2c14() : m_8(0), m_12(8) {} virtual ~A_00de2c14(); };
struct A2_00de2c14 : A_00de2c14 { hkBool m_16; A2_00de2c14() : m_16(true) {} virtual ~A2_00de2c14(); };
struct K_00de2c14 { virtual void k(); };
struct H_00de2c14 : K_00de2c14 { RO* m_4; H_00de2c14(RO* o) : m_4(o) { o->addReference(); } virtual void k(); };
struct B_00de2c14 : A2_00de2c14 { H_00de2c14 m_20; int m_28; char m_32; B_00de2c14(RO* o, char c); virtual ~B_00de2c14(); };
B_00de2c14::B_00de2c14(RO* o, char c) : m_20(o), m_32(c) {}
