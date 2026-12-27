// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd40d8 { char m_bool; hkBool_00dd40d8() {} hkBool_00dd40d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd40d8 { int m_finishing; };
struct hkThreadMemory_00dd40d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd40d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd40d8 { hkBaseObject_00dd40d8() { }  hkBaseObject_00dd40d8(int) {} virtual ~hkBaseObject_00dd40d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd40d8 : hkBaseObject_00dd40d8 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd40d8() : m_referenceCount(1) {} hkReferencedObject_00dd40d8(const hkReferencedObject_00dd40d8&) { m_referenceCount = 1; }
    hkReferencedObject_00dd40d8(hkFinishLoadedObjectFlag_00dd40d8) {}
    virtual ~hkReferencedObject_00dd40d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd40d8* b = static_cast<hkReferencedObject_00dd40d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd40d8* b = static_cast<hkReferencedObject_00dd40d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd40d8> struct hkArray_00dd40d8 { T_00dd40d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd40d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd40d8(hkFinishLoadedObjectFlag_00dd40d8) {}
  ~hkArray_00dd40d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd40d8), 24); }
  T_00dd40d8& operator[](int i) { return m_data[i]; } const T_00dd40d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd40d8* begin() { return m_data; }
  void pushBack(const T_00dd40d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd40d8)); m_data[m_size] = t; m_size++; }
  static void cpy(T_00dd40d8* d, const T_00dd40d8* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
  hkArray_00dd40d8& operator=(const hkArray_00dd40d8& a) { if (a.m_size > (m_capacityAndFlags & 0x3fffffff)) { if (m_capacityAndFlags >= 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd40d8), 24); int n = a.m_size; m_data = (T_00dd40d8*)TM->allocateChunk(n * sizeof(T_00dd40d8), 24); m_capacityAndFlags = a.m_size | (m_capacityAndFlags & 0x40000000); } m_size = a.m_size; int k = m_size; const T_00dd40d8* q = a.m_data; T_00dd40d8* d = m_data; for (int i = 0; i < k; i++) d[i] = q[i]; return *this; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct A1_00dd40d8 { virtual ~A1_00dd40d8() {} virtual void a(); }; struct A2_00dd40d8 { virtual ~A2_00dd40d8() {} virtual void b(); virtual void b1(); virtual void b2(); }; struct A3_00dd40d8 { virtual ~A3_00dd40d8() {} virtual void c(); }; struct A4_00dd40d8 { virtual ~A4_00dd40d8() {} virtual void d(); };
struct CF_00dd40d8 : hkReferencedObject_00dd40d8, A1_00dd40d8, A2_00dd40d8, A3_00dd40d8, A4_00dd40d8 { u32 z[2]; int m_type; u32 z2[3]; CF_00dd40d8() __asm__("fn_00dd358c"); virtual void e0(); virtual void e1(); virtual void e2(); virtual void e3(); virtual void e4(); };
struct FL_00dd40d8 : CF_00dd40d8 { hkArray_00dd40d8<const CF_00dd40d8*> m_f; FL_00dd40d8(const hkArray_00dd40d8<const CF_00dd40d8*>& a); virtual void g(); };
FL_00dd40d8::FL_00dd40d8(const hkArray_00dd40d8<const CF_00dd40d8*>& a) { m_type = 3; m_f = a; for (int i = 0; i < m_f.getSize(); i++) m_f[i]->addReference(); }
// as ._ZN11FL_00dd40d8C1ERK16hkArray_00dd40d8IPK11CF_00dd40d8E 00dd40d8
// as ._ZN11FL_00dd40d8C2ERK16hkArray_00dd40d8IPK11CF_00dd40d8E 00dd4370
