// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ddab78 { char m_bool; hkBool_00ddab78() {} hkBool_00ddab78(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ddab78 { int m_finishing; };
struct hkThreadMemory_00ddab78 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ddab78* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ddab78 { hkBaseObject_00ddab78() {} virtual ~hkBaseObject_00ddab78() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ddab78 : hkBaseObject_00ddab78 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00ddab78() : m_referenceCount(1) {} 
    hkReferencedObject_00ddab78(hkFinishLoadedObjectFlag_00ddab78) {}
    virtual ~hkReferencedObject_00ddab78() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ddab78* b = static_cast<hkReferencedObject_00ddab78*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ddab78* b = static_cast<hkReferencedObject_00ddab78*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ddab78> struct hkArray_00ddab78 { T_00ddab78* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ddab78() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ddab78(hkFinishLoadedObjectFlag_00ddab78) {}
  ~hkArray_00ddab78() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ddab78), 24); }
  T_00ddab78& operator[](int i) { return m_data[i]; } const T_00ddab78& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ddab78* begin() { return m_data; }
  void pushBack(const T_00ddab78& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ddab78)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CC_00ddab78 : hkReferencedObject_00ddab78 { hkArray_00ddab78<u16> m_8; hkArray_00ddab78<u8> m_20; void a(const int* p, int n); };
void CC_00ddab78::a(const int* p, int n) { hkArray_00ddab78<u8>& a = m_20; if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 1); a.m_data[a.m_size++] = n; for (int i = 0; i < n; i++) { const int v = p[i]; hkArray_00ddab78<u16>& a = m_8; if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 2); a.m_data[a.m_size++] = v; } }
// as ._ZN11CC_00ddab781aEPKii 00ddab78
