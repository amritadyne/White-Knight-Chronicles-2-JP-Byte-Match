// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd4cd4 { char m_bool; hkBool_00dd4cd4() {} hkBool_00dd4cd4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd4cd4 { int m_finishing; };
struct hkThreadMemory_00dd4cd4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd4cd4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd4cd4 {  virtual ~hkBaseObject_00dd4cd4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd4cd4 : hkBaseObject_00dd4cd4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd4cd4() { m_referenceCount = 1; } 
    hkReferencedObject_00dd4cd4(hkFinishLoadedObjectFlag_00dd4cd4) {}
    virtual ~hkReferencedObject_00dd4cd4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd4cd4* b = static_cast<hkReferencedObject_00dd4cd4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd4cd4* b = static_cast<hkReferencedObject_00dd4cd4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd4cd4> struct hkArray_00dd4cd4 { T_00dd4cd4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd4cd4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd4cd4(hkFinishLoadedObjectFlag_00dd4cd4) {}
  ~hkArray_00dd4cd4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd4cd4), 24); }
  T_00dd4cd4& operator[](int i) { return m_data[i]; } const T_00dd4cd4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd4cd4* begin() { return m_data; }
  void pushBack(const T_00dd4cd4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd4cd4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00dd4cd4 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00dd4cd4> static inline void sa(SC_00dd4cd4* c, const char* nm, const hkArray_00dd4cd4<T_00dd4cd4>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd4cd4)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00dd4cd4), s); } }struct Kl_00dd4cd4; extern const Kl_00dd4cd4 g_0157a584; struct Sx_00dd4cd4 : hkReferencedObject_00dd4cd4 { u32 z[4]; void cs(SC_00dd4cd4* c, const void* k) const __asm__("fn_00d80ec4"); }; struct Tg_00dd4cd4 { u32 z[4]; }; struct Sm_00dd4cd4 : Sx_00dd4cd4 { hkArray_00dd4cd4<Tg_00dd4cd4> m_24, m_36; hkArray_00dd4cd4<u8> m_48; void cs(SC_00dd4cd4* c) const; }; void Sm_00dd4cd4::cs(SC_00dd4cd4* c) const { sa(c, "Vertices", m_24); sa(c, "Triangles", m_36); sa(c, "MaterialIds", m_48); Sx_00dd4cd4::cs(c, &g_0157a584); }
// as ._ZNK11Sm_00dd4cd42csEP11SC_00dd4cd4 00dd4cd4
