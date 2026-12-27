// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de1690 { char m_bool; hkBool_00de1690() {} hkBool_00de1690(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de1690 { int m_finishing; };
struct hkThreadMemory_00de1690 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de1690* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de1690 {  virtual ~hkBaseObject_00de1690() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de1690 : hkBaseObject_00de1690 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de1690() { m_referenceCount = 1; } 
    hkReferencedObject_00de1690(hkFinishLoadedObjectFlag_00de1690) {}
    virtual ~hkReferencedObject_00de1690() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de1690* b = static_cast<hkReferencedObject_00de1690*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de1690* b = static_cast<hkReferencedObject_00de1690*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de1690> struct hkArray_00de1690 { T_00de1690* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de1690() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de1690(hkFinishLoadedObjectFlag_00de1690) {}
  ~hkArray_00de1690() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de1690), 24); }
  T_00de1690& operator[](int i) { return m_data[i]; } const T_00de1690& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de1690* begin() { return m_data; }
  void pushBack(const T_00de1690& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de1690)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de1690 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct In_00de1690; struct Cd_00de1690 { u32 a, b; const void* m_8; }; struct Ou_00de1690 { hkV_00de1690 m_0; float m_16; int m_20; u32 y[2]; u32 m_32[8]; int m_64; Ou_00de1690() { m_16 = 1.0f; m_20 = -1; m_32[0] = 0xffffffff; m_64 = 0; } void ch(const void* t, const Ou_00de1690& o) __asm__("fn_00c8e034"); }; struct Co_00de1690 { virtual void a(const Cd_00de1690& c, const Ou_00de1690& o); float m_4; }; struct Sh_00de1690 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual hkBool_00de1690 r(const In_00de1690& i, Ou_00de1690& o) const; }; struct PS_00de1690 : Sh_00de1690 { void c(const In_00de1690& i, const Cd_00de1690& c, Co_00de1690& k) const; };
void PS_00de1690::c(const In_00de1690& i, const Cd_00de1690& c, Co_00de1690& k) const { Ou_00de1690 o; o.m_16 = k.m_4; const Sh_00de1690& s = *this; if (s.r(i, o)) { o.ch(c.m_8, o); k.a(c, o); } }
// as ._ZNK11PS_00de16901cERK11In_00de1690RK11Cd_00de1690R11Co_00de1690 00de1690
