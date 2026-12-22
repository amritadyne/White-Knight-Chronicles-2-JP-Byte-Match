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
struct X0_00cdaebc { virtual void k(); void* operator new(unsigned int n) { hkReferencedObject* b = (hkReferencedObject*)hkThreadMemory__s_threadMemoryInstance->allocateChunk(n, 22); b->m_memSizeAndFlags = n; return b; } void operator delete(void* p) {} char p[96]; };
struct X1_00cdaebc : X0_00cdaebc { X1_00cdaebc(); };
struct X_00cdaebc : X1_00cdaebc { virtual void k(); X_00cdaebc() {} };
extern "C" void fn_00cda338(void* p);
struct A_00cdaebc { char p[20]; A_00cdaebc(); virtual void k(); };
struct B_00cdaebc : A_00cdaebc { void* m_24; int m_28; int m_32; hkInplaceArray<void*, 16> m_36; int m_112; int m_116; int m_120; int m_124; virtual void k(); B_00cdaebc(); };
B_00cdaebc::B_00cdaebc() : m_28(0), m_32(0) {
    m_112 = 0;
    m_116 = 0;
    m_120 = 0;
    m_124 = 0;
    m_24 = new X_00cdaebc; }
struct X0_00cdbfe8 { virtual void k(); void* operator new(unsigned int n) { hkReferencedObject* b = (hkReferencedObject*)hkThreadMemory__s_threadMemoryInstance->allocateChunk(n, 22); b->m_memSizeAndFlags = n; return b; } void operator delete(void* p) {} char p[96]; };
struct X1_00cdbfe8 : X0_00cdbfe8 { X1_00cdbfe8(); };
struct X_00cdbfe8 : X1_00cdbfe8 { virtual void k(); X_00cdbfe8() {} };
extern "C" void fn_00cda338(void* p);
struct A_00cdbfe8 { char p[20]; A_00cdbfe8(); virtual void k(); };
struct B_00cdbfe8 : A_00cdbfe8 { void* m_24; int m_28; int m_32; hkInplaceArray<void*, 16> m_36; int m_112; int m_116; int m_120; int m_124; virtual void k(); B_00cdbfe8(); };
B_00cdbfe8::B_00cdbfe8() : m_28(0), m_32(0) {
    m_112 = 0;
    m_116 = 0;
    m_120 = 0;
    m_124 = 0;
    m_24 = new X_00cdbfe8; }
