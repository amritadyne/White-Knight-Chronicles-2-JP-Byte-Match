// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
  hkArray& operator=(const hkArray& a) { if (a.m_size > (m_capacityAndFlags & 0x3fffffff)) { if (m_capacityAndFlags >= 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); int n = a.m_size; m_data = (T*)TM->allocateChunk(n * sizeof(T), 24); m_capacityAndFlags = a.m_size | (m_capacityAndFlags & 0x40000000); } m_size = a.m_size; int k = m_size; const T* q = a.m_data; T* d = m_data; for (int i = 0; i < k; i++) d[i] = q[i]; return *this; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct A1 { virtual ~A1() {} virtual void a(); }; struct A2 { virtual ~A2() {} virtual void b(); virtual void b1(); virtual void b2(); }; struct A3 { virtual ~A3() {} virtual void c(); }; struct A4 { virtual ~A4() {} virtual void d(); };
struct CF : hkReferencedObject, A1, A2, A3, A4 { u32 z[2]; int m_type; u32 z2[3]; CF() __asm__("fn_00dd358c"); virtual void e0(); virtual void e1(); virtual void e2(); virtual void e3(); virtual void e4(); };
struct FL : CF { hkArray<const CF*> m_f; FL(const hkArray<const CF*>& a); virtual void g(); };
FL::FL(const hkArray<const CF*>& a) { m_type = 3; m_f = a; for (int i = 0; i < m_f.getSize(); i++) m_f[i]->addReference(); }
// as ._ZN2FLC1ERK7hkArrayIPK2CFE 00dd40d8
// as ._ZN2FLC2ERK7hkArrayIPK2CFE 00dd4370
