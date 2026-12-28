// flags: -O3 -fno-strict-aliasing -fno-exceptions
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d174d8 { char m_bool; hkBool_00d174d8() {} hkBool_00d174d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d174d8 { int m_finishing; };
struct hkThreadMemory_00d174d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d174d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d174d8 {  virtual ~hkBaseObject_00d174d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d174d8 : hkBaseObject_00d174d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d174d8() { m_referenceCount = 1; } 
    hkReferencedObject_00d174d8(hkFinishLoadedObjectFlag_00d174d8) {}
    virtual ~hkReferencedObject_00d174d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d174d8* b = static_cast<hkReferencedObject_00d174d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d174d8* b = static_cast<hkReferencedObject_00d174d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d174d8> struct hkArray_00d174d8 { T_00d174d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d174d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d174d8(hkFinishLoadedObjectFlag_00d174d8) {}
  ~hkArray_00d174d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d174d8), 24); }
  T_00d174d8& operator[](int i) { return m_data[i]; } const T_00d174d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d174d8* begin() { return m_data; }
  void pushBack(const T_00d174d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d174d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pr_00d174d8 { const char* a; const char* b; }; struct Mp_00d174d8; extern "C" void fn_01056a84(Mp_00d174d8& m, const char* k, const char* v); 
#define S fn_01056a84
struct Wp_00d174d8 { void* p; Wp_00d174d8(const void* q) : p((void*)q) {} }; struct Mp_00d174d8 { u32 a[4]; Mp_00d174d8(Wp_00d174d8 p) __asm__("fn_01056a94"); }; struct Ba_00d174d8 {  virtual void v0(); u32 z[7]; Ba_00d174d8(const void* q) __asm__("fn_00cee8ac"); }; struct BR_00d174d8 : Ba_00d174d8 { hkArray_00d174d8<int> m_32; Mp_00d174d8 m_44, m_60; void r(const Pr_00d174d8* p) { if (p) { for (int i = 0; p[i].a; i++) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); } } } BR_00d174d8(const Pr_00d174d8* p, const void* q); virtual void v0(); };
BR_00d174d8::BR_00d174d8(const Pr_00d174d8* p, const void* q) : Ba_00d174d8(q), m_44(p), m_60(p) { if (p) for (int i = 0; p[i].a != 0; ++i) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); } }
