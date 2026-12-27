// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3fec8 { char m_bool; hkBool_00f3fec8() {} hkBool_00f3fec8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3fec8 { int m_finishing; };
struct hkThreadMemory_00f3fec8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3fec8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3fec8 {  virtual ~hkBaseObject_00f3fec8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f3fec8 : hkBaseObject_00f3fec8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f3fec8() { m_referenceCount = 1; } 
    hkReferencedObject_00f3fec8(hkFinishLoadedObjectFlag_00f3fec8) {}
    virtual ~hkReferencedObject_00f3fec8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3fec8* b = static_cast<hkReferencedObject_00f3fec8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3fec8* b = static_cast<hkReferencedObject_00f3fec8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3fec8> struct hkArray_00f3fec8 { T_00f3fec8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3fec8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3fec8(hkFinishLoadedObjectFlag_00f3fec8) {}
  ~hkArray_00f3fec8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3fec8), 24); }
  T_00f3fec8& operator[](int i) { return m_data[i]; } const T_00f3fec8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3fec8* begin() { return m_data; }
  void pushBack(const T_00f3fec8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3fec8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Fg_00f3fec8 { u8 f; }; struct Pj_00f3fec8 { u32 y_[1]; }; struct Pr_00f3fec8 { virtual ~Pr_00f3fec8(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void st(float t); u32 z[2]; Fg_00f3fec8 m_12; u32 m_16; float m_20; void s2(float t) { m_20 += t; st(t); } void rr() __asm__("fn_00c922e8"); }; struct GS_00f3fec8 { u32 z[11]; hkArray_00f3fec8<Pr_00f3fec8*> m_44; void st(float t); };
void GS_00f3fec8::st(float t) {  { const int n = m_44.getSize(); for (int i = 0; i < n; i++) { Pr_00f3fec8* p = m_44[i]; if (!(p->m_12.f & 1)) { p->s2(t); } } } { const int n = m_44.getSize(); for (int i = 0; i < n; i++) { Fg_00f3fec8& f = m_44[i]->m_12; f.f &= ~2; } } int n = m_44.getSize(); for (int i = 0; i < n; i++) { Pr_00f3fec8* p = m_44[i]; if (p->m_12.f & 1) { p->rr(); m_44.removeAt(i); i--; n--; } } }
// as ._ZN11GS_00f3fec82stEf 00f3fec8
