#include "wkc2.h"
struct hkBool_00cf3c40 { char m_bool; hkBool_00cf3c40(bool b) { m_bool = b; } };
struct hkBaseObject_00cf3c40 { virtual ~hkBaseObject_00cf3c40() {} virtual void __first_virtual(); };
struct hkThreadMemory_00cf3c40 { virtual void* alignedAllocate(int align, int n, int cls); virtual void alignedFree(void* p); void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory_00cf3c40* hkThreadMemory__s_threadMemoryInstance;
struct hkReferencedObject_00cf3c40 : hkBaseObject_00cf3c40 {
    u16 m_memSizeAndFlags;
    u16 m_referenceCount;
    hkReferencedObject_00cf3c40() { m_referenceCount = 1; }
    virtual ~hkReferencedObject_00cf3c40() {}
    void* operator new(unsigned int n) { hkReferencedObject_00cf3c40* b = static_cast<hkReferencedObject_00cf3c40*>(hkThreadMemory__s_threadMemoryInstance->allocateChunk(n, 22)); b->m_memSizeAndFlags = (u16)n; return b; }
    void operator delete(void* p) {}
    void removeReference() const __asm__("fn_00c922e8");
};
struct hkStreamReader_00cf3c40 : hkReferencedObject_00cf3c40 { };
enum Ty { TA, TB, TC };
struct TM2_00cf3c40 { void dealloc(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeChunk(void* p, int n, int c) __asm__("fn_00c90708"); };
#define TMI ((TM2_00cf3c40*)hkThreadMemory__s_threadMemoryInstance)
struct tlsr_00cf3c40 { void* f_0; }; extern __thread tlsr_00cf3c40 tls_r;
extern "C" void fn_00c8f930(void* mem, void* p, int n, int cls); extern "C" void* fn_00c8f588(void* mem, int n, int cls); extern "C" void fn_00c90708(void* mem, void* p);

extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf3c40> struct hkArray_00cf3c40 { T_00cf3c40* m_data; int m_size; int m_cap;
  hkArray_00cf3c40() : m_data(0), m_size(0), m_cap(0x80000000) {}
  hkArray_00cf3c40(T_00cf3c40* p, int n, int c) : m_data(p), m_size(n), m_cap(c | 0x80000000) {}
  ~hkArray_00cf3c40() { if ((m_cap & 0x80000000) == 0) fn_00c8f930(tls_r.f_0, m_data, (m_cap & 0x3fffffff) * sizeof(T_00cf3c40), 24); }
  void pushBack(const T_00cf3c40& t) { if (m_size == (m_cap & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf3c40)); m_data[m_size] = t; m_size++; }
  T_00cf3c40& expandOne() { if (m_size == (m_cap & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf3c40)); T_00cf3c40* p = m_data + m_size; m_size++; return *p; } };
template <class T_00cf3c40, int N> struct hkInplaceArray_00cf3c40 : hkArray_00cf3c40<T_00cf3c40> { T_00cf3c40 m_st[N]; hkInplaceArray_00cf3c40() : hkArray_00cf3c40<T_00cf3c40>(m_st, 0, N) {} };
struct hkCS_00cf3c40 { int x[3]; hkCS_00cf3c40(); ~hkCS_00cf3c40(); };
extern "C" void fn_00cb8350(void* s); extern "C" void fn_00cb8e40(void* s);

struct RO_00cf3c40 : hkReferencedObject_00cf3c40 { void addReference() const __asm__("fn_00c91ca4"); };
typedef __vector float V4;
extern "C" void mtxinit(void* p) __asm__("fopen");
extern void* tab_00cf3c40[];
static inline int cnt_00cf3c40(void** p) { int n = 0; while (*p) { p++; n++; } return n; }
extern "C" void mtx_00cf3c40(void* p, void* q) __asm__("fn_01056a94"); struct Wp_00cf3c40_00cf3c40 { void* p; Wp_00cf3c40_00cf3c40(const void* q) : p((void*)q) {} }; struct Mp_00cf3c40_00cf3c40 { int a[4]; Mp_00cf3c40_00cf3c40(Wp_00cf3c40_00cf3c40 p) __asm__("fn_01056a94"); }; struct B_00cf3c40_00cf3c40 : hkReferencedObject_00cf3c40 { hkArray_00cf3c40<void*> m_8; Mp_00cf3c40_00cf3c40 m_20; B_00cf3c40_00cf3c40() : m_8(tab_00cf3c40, cnt_00cf3c40(tab_00cf3c40), cnt_00cf3c40(tab_00cf3c40)), m_20(this) {} virtual ~B_00cf3c40_00cf3c40(); };
B_00cf3c40_00cf3c40* f_00cf3c40() { return new B_00cf3c40_00cf3c40; }
// as ._Z10f_00cf3c40v 00cf3c40
