// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d91960 { char m_bool; hkBool_00d91960() {} hkBool_00d91960(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d91960 { int m_finishing; };
struct hkThreadMemory_00d91960 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d91960* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d91960 { virtual ~hkBaseObject_00d91960() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d91960 : hkBaseObject_00d91960 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d91960() { m_referenceCount = 1; }
    hkReferencedObject_00d91960(hkFinishLoadedObjectFlag_00d91960) {}
    virtual ~hkReferencedObject_00d91960() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d91960* b = static_cast<hkReferencedObject_00d91960*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d91960* b = static_cast<hkReferencedObject_00d91960*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d91960> struct hkArray_00d91960 { T_00d91960* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d91960() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d91960(hkFinishLoadedObjectFlag_00d91960) {}
  ~hkArray_00d91960() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d91960), 24); }
  T_00d91960& operator[](int i) { return m_data[i]; } const T_00d91960& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d91960* begin() { return m_data; }
  void pushBack(const T_00d91960& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d91960)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00d91960 : hkReferencedObject_00d91960 { u32 m_8; int m_12; Sh_00d91960(hkFinishLoadedObjectFlag_00d91960 f) : hkReferencedObject_00d91960(f) { if (f.m_finishing) m_12 = 0; } virtual void s0(); };
struct SR_00d91960 : Sh_00d91960 { SR_00d91960(hkFinishLoadedObjectFlag_00d91960 f) : Sh_00d91960(f) { m_12 = 26; } virtual void s1(); }; struct Cx_00d91960 : SR_00d91960 { float m_16; Cx_00d91960(hkFinishLoadedObjectFlag_00d91960 f) : SR_00d91960(f) { m_12 = 17; } virtual void s2(); };
extern float g_x; struct Cy_00d91960 : Cx_00d91960 { static void ini() { if (g_x < 0.0f) { g_x = cal(); } } static float cal() { for (float x = 0; x < 1.1f; x += 0.01f) { if ((int)(x * 100.0f) == 100) { return 1.0f - x; } } return 0; } Cy_00d91960(hkFinishLoadedObjectFlag_00d91960 f); virtual void s3(); };
Cy_00d91960::Cy_00d91960(hkFinishLoadedObjectFlag_00d91960 f) : Cx_00d91960(f) { if (f.m_finishing) { ini(); } m_12 = 2; }
// as ._ZN11Cy_00d91960C1E33hkFinishLoadedObjectFlag_00d91960 00d91960
// as ._ZN11Cy_00d91960C2E33hkFinishLoadedObjectFlag_00d91960 00d91ce8
