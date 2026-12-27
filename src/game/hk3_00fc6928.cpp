// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fc6928 { char m_bool; hkBool_00fc6928() {} hkBool_00fc6928(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fc6928 { int m_finishing; };
struct hkThreadMemory_00fc6928 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fc6928* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fc6928 {  virtual ~hkBaseObject_00fc6928() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fc6928 : hkBaseObject_00fc6928 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00fc6928() : m_referenceCount(1) {} 
    hkReferencedObject_00fc6928(hkFinishLoadedObjectFlag_00fc6928) {}
    virtual ~hkReferencedObject_00fc6928() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fc6928* b = static_cast<hkReferencedObject_00fc6928*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fc6928* b = static_cast<hkReferencedObject_00fc6928*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fc6928> struct hkArray_00fc6928 { T_00fc6928* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fc6928() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fc6928(hkFinishLoadedObjectFlag_00fc6928) {}
  ~hkArray_00fc6928() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fc6928), 24); }
  T_00fc6928& operator[](int i) { return m_data[i]; } const T_00fc6928& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fc6928* begin() { return m_data; }
  void pushBack(const T_00fc6928& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fc6928)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_01057194(void*, void*, int, int); void* fn_01057264(void*, int, int); void fn_01057274(const void*); } struct B_00fc6928; template <class T_00fc6928> struct Aq_00fc6928 { T_00fc6928* d; int n; int c; int cp() const { return c & 0x3fffffff; } T_00fc6928& operator[](int i) { return d[i]; } const T_00fc6928& operator[](int i) const { return d[i]; } Aq_00fc6928& operator=(const Aq_00fc6928& a) { if (cp() < a.n) { if (c >= 0) fn_01057194(TM, d, cp() * sizeof(T_00fc6928), 24); int k = a.n; d = (T_00fc6928*)fn_01057264(TM, k * sizeof(T_00fc6928), 24); c = int(a.n | (c & 0x40000000)); } n = a.n; cpy(d, a.d, n); return *this; } static void cpy(T_00fc6928* p, const T_00fc6928* q, int k) { for (int i = 0; i < k; i++) p[i] = q[i]; } }; struct R0_00fc6928 { u32 a, b; }; struct R_00fc6928 { u32 z[2]; Aq_00fc6928<B_00fc6928*> m_8, m_20; u32 m_32[3]; void* m_44; R_00fc6928(const Aq_00fc6928<B_00fc6928*>& a, const Aq_00fc6928<B_00fc6928*>& b, void* s); };
static inline void ar(Aq_00fc6928<B_00fc6928*>& q) { for (int i = 0; i < q.n; i++) { if (q[i]) fn_01057274(q[i]); } }
R_00fc6928::R_00fc6928(const Aq_00fc6928<B_00fc6928*>& a, const Aq_00fc6928<B_00fc6928*>& b, void* s) { m_44 = s; m_8 = a; m_20 = b; ar(m_8); ar(m_20); }
// as ._ZN10R_00fc6928C1ERK11Aq_00fc6928IP10B_00fc6928ES5_Pv 00fc6928
