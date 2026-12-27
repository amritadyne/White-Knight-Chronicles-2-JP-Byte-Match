// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d84930 { char m_bool; hkBool_00d84930() {} hkBool_00d84930(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d84930 { int m_finishing; };
struct hkThreadMemory_00d84930 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d84930* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d84930 {  virtual ~hkBaseObject_00d84930() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d84930 : hkBaseObject_00d84930 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d84930() { m_referenceCount = 1; } 
    hkReferencedObject_00d84930(hkFinishLoadedObjectFlag_00d84930) {}
    virtual ~hkReferencedObject_00d84930() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d84930* b = static_cast<hkReferencedObject_00d84930*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d84930* b = static_cast<hkReferencedObject_00d84930*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d84930> struct hkArray_00d84930 { T_00d84930* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d84930() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d84930(hkFinishLoadedObjectFlag_00d84930) {}
  ~hkArray_00d84930() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d84930), 24); }
  T_00d84930& operator[](int i) { return m_data[i]; } const T_00d84930& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d84930* begin() { return m_data; }
  void pushBack(const T_00d84930& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d84930)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d84930 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tx_00d84930 { void fr(void* p) __asm__("fn_00c90708"); }; struct Sp_00d84930 { u32 z[5]; hkReferencedObject_00d84930** m_20; int m_24; u16 m_28; hkBool_00d84930 m_30; u8 m_31; u32 y[8]; ~Sp_00d84930() { for (int i = 0; i < m_24; i++) rr(m_20[i]); if (m_30) TM->deallocateChunk(m_20, m_24 * 4, 40); } static void rr(hkReferencedObject_00d84930* o) __asm__("fn_00c922e8"); }; struct Bs_00d84930 : hkReferencedObject_00d84930 { u32 m_8, m_12;  void operator delete(void* p) { hkReferencedObject_00d84930* b = static_cast<hkReferencedObject_00d84930*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 40); }  virtual ~Bs_00d84930() {} }; struct Ct_00d84930 { virtual ~Ct_00d84930() {} }; struct Sc_00d84930 : Bs_00d84930, Ct_00d84930 { virtual ~Sc_00d84930() {} virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); }; struct Ex_00d84930 : Sc_00d84930 { u32 z[40]; void* m_180; u32 y; hkBool_00d84930 m_188, m_189; Sp_00d84930* m_192; int m_196; hkArray_00d84930<u16> m_200; virtual ~Ex_00d84930(); };
Ex_00d84930::~Ex_00d84930() { for (int i = 0; i < m_196; i++) { Sp_00d84930& s = m_192[i]; for (int j = 0; j < s.m_24; j++) Sp_00d84930::rr(s.m_20[j]); if (s.m_30) TM->deallocateChunk(s.m_20, s.m_24 * 4, 40); } if (m_188) ((Tx_00d84930*)TM)->fr(m_180); if (m_189) ((Tx_00d84930*)TM)->fr(m_192); }
// as ._ZN11Ex_00d84930D0Ev 00d84930
