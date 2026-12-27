// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd46d0 { char m_bool; hkBool_00fd46d0() {} hkBool_00fd46d0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd46d0 { int m_finishing; };
struct hkThreadMemory_00fd46d0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd46d0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd46d0 {  virtual ~hkBaseObject_00fd46d0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fd46d0 : hkBaseObject_00fd46d0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fd46d0() { m_referenceCount = 1; } 
    hkReferencedObject_00fd46d0(hkFinishLoadedObjectFlag_00fd46d0) {}
    virtual ~hkReferencedObject_00fd46d0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd46d0* b = static_cast<hkReferencedObject_00fd46d0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd46d0* b = static_cast<hkReferencedObject_00fd46d0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd46d0> struct hkArray_00fd46d0 { T_00fd46d0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd46d0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd46d0(hkFinishLoadedObjectFlag_00fd46d0) {}
  ~hkArray_00fd46d0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd46d0), 24); }
  T_00fd46d0& operator[](int i) { return m_data[i]; } const T_00fd46d0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd46d0* begin() { return m_data; }
  void pushBack(const T_00fd46d0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd46d0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Aa_00fd46d0 { int a[4], b[4]; }; static inline u32 cv(int x) { return (u32)(((x >> 31) | 0x80000000) ^ x) >> 1; } struct Ab_00fd46d0 { u32 a[3]; int k; u32 b[3]; void s(const Aa_00fd46d0& x, int k); };
void Ab_00fd46d0::s(const Aa_00fd46d0& x, int k_) { a[0] = cv(x.a[0]); a[1] = cv(x.a[1]); a[2] = cv(x.a[2]); k = k_; const int* q = x.b; b[0] = cv(q[0]) + 1; b[1] = cv(q[1]) + 1; b[2] = cv(q[2]) + 1; }
// as ._ZN11Ab_00fd46d01sERK11Aa_00fd46d0i 00fd46d0
