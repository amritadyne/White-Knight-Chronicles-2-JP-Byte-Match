// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f58980 { char m_bool; hkBool_00f58980() {} hkBool_00f58980(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f58980 { int m_finishing; };
struct hkThreadMemory_00f58980 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f58980* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f58980 {  virtual ~hkBaseObject_00f58980() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f58980 : hkBaseObject_00f58980 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f58980() { m_referenceCount = 1; } 
    hkReferencedObject_00f58980(hkFinishLoadedObjectFlag_00f58980) {}
    virtual ~hkReferencedObject_00f58980() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f58980* b = static_cast<hkReferencedObject_00f58980*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f58980* b = static_cast<hkReferencedObject_00f58980*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f58980> struct hkArray_00f58980 { T_00f58980* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f58980() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f58980(hkFinishLoadedObjectFlag_00f58980) {}
  ~hkArray_00f58980() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f58980), 24); }
  T_00f58980& operator[](int i) { return m_data[i]; } const T_00f58980& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f58980* begin() { return m_data; }
  void pushBack(const T_00f58980& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f58980)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f58980 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00f58980 { hkV_00f58980 c[4]; }; struct Wh_00f58980 { hkV_00f58980 m_0; Tf_00f58980 m_16; hkV_00f58980 m_80; }; struct W3_00f58980 : hkV_00f58980 { void tr(const Tf_00f58980& t, const hkV_00f58980& v) __asm__("fn_01057324"); }; extern "C" hkV_00f58980 fn_010571f4(const Tf_00f58980& t, const hkV_00f58980& v); struct LC_00f58980 { u32 z[4]; Wh_00f58980* m_16; void f(void*, int i, u32 o); };
void LC_00f58980::f(void*, int i, u32 o) { const Tf_00f58980& t = m_16[i].m_16; W3_00f58980 v; v.tr(t, *(hkV_00f58980*)o); v(2) = 0.0f; *(hkV_00f58980*)o = fn_010571f4(t, v); }
// as ._ZN11LC_00f589801fEPvij 00f58980
