// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d75fb8 { char m_bool; hkBool_00d75fb8() {} hkBool_00d75fb8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d75fb8 { int m_finishing; };
struct hkThreadMemory_00d75fb8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d75fb8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d75fb8 { hkBaseObject_00d75fb8() {} virtual ~hkBaseObject_00d75fb8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d75fb8 : hkBaseObject_00d75fb8 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d75fb8() : m_referenceCount(1) {} hkReferencedObject_00d75fb8(const hkReferencedObject_00d75fb8&) { m_referenceCount = 1; }
    hkReferencedObject_00d75fb8(hkFinishLoadedObjectFlag_00d75fb8) {}
    virtual ~hkReferencedObject_00d75fb8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d75fb8* b = static_cast<hkReferencedObject_00d75fb8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d75fb8* b = static_cast<hkReferencedObject_00d75fb8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d75fb8> struct hkArray_00d75fb8 { T_00d75fb8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d75fb8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d75fb8(hkFinishLoadedObjectFlag_00d75fb8) {}
  ~hkArray_00d75fb8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d75fb8), 24); }
  T_00d75fb8& operator[](int i) { return m_data[i]; } const T_00d75fb8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d75fb8* begin() { return m_data; }
  void pushBack(const T_00d75fb8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d75fb8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct A8_00d75fb8 { u32* d; int n; int c; void rr(int k, int s) __asm__("fn_00c86700"); void rv(int k, int s) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = 2 * o; rr(k < c2 ? c2 : k, s); } } void ss(int k, int s) { rv(k, s); n = k; } }; 
void f_00d75fb8(int t, int n, int b, A8_00d75fb8& o) { switch (t) { case 3: { const int k = o.n; o.ss(k + n, 4); u32* p = o.d + k; for (int i = 0; i < n; i++) p[i] = (u16)(b + i); break; } case 4: { const int k = o.n; o.ss(k + (n - 2) * 3, 4); u32* p = o.d + k; for (int i = 2; i < n; i++) { *p++ = b + i - 2; if ((i & 1) == 0) { *p++ = b + i - 1; *p++ = b + i; } else { *p++ = b + i; *p++ = b + i - 1; } } break; } } }
// as ._Z10f_00d75fb8iiiR11A8_00d75fb8 00d75fb8
