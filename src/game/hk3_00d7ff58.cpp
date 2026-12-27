// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7ff58 { char m_bool; hkBool_00d7ff58() {} hkBool_00d7ff58(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7ff58 { int m_finishing; };
struct hkThreadMemory_00d7ff58 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7ff58* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7ff58 { hkBaseObject_00d7ff58() { }  hkBaseObject_00d7ff58(int) {} virtual ~hkBaseObject_00d7ff58() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d7ff58 : hkBaseObject_00d7ff58 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d7ff58() : m_referenceCount(1) {} hkReferencedObject_00d7ff58(const hkReferencedObject_00d7ff58&) { m_referenceCount = 1; }
    hkReferencedObject_00d7ff58(hkFinishLoadedObjectFlag_00d7ff58) {}
    virtual ~hkReferencedObject_00d7ff58() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7ff58* b = static_cast<hkReferencedObject_00d7ff58*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7ff58* b = static_cast<hkReferencedObject_00d7ff58*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7ff58> struct hkArray_00d7ff58 { T_00d7ff58* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7ff58() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7ff58(hkFinishLoadedObjectFlag_00d7ff58) {}
  ~hkArray_00d7ff58() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7ff58), 24); }
  T_00d7ff58& operator[](int i) { return m_data[i]; } const T_00d7ff58& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7ff58* begin() { return m_data; }
  void pushBack(const T_00d7ff58& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7ff58)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d7ff58 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Bo_00d7ff58 { u32 z; void* m_4; u32 y; const Bo_00d7ff58* m_12; }; struct Cp_00d7ff58 { hkV_00d7ff58 p, n; void operator=(const Cp_00d7ff58& o) { p.q = o.p.q; n.q = o.n.q; } float d() const { return n(3); } }; struct Ev_00d7ff58 { Cp_00d7ff58 c; const Bo_00d7ff58* m_32; const Bo_00d7ff58* m_36; }; static inline const Bo_00d7ff58* rt(const Bo_00d7ff58* b) { while (b->m_12) b = b->m_12; return b; } struct CC_00d7ff58 { u32 v; float m_4; u32 z[2]; Cp_00d7ff58 m_16; const Bo_00d7ff58* m_48; void* m_52; const Bo_00d7ff58* m_56; void* m_60; void a(const Ev_00d7ff58& e); };
void CC_00d7ff58::a(const Ev_00d7ff58& e) {  if (!m_48 || e.c.d() < m_16.d()) { m_16 = e.c; m_48 = rt(e.m_32); m_52 = e.m_32->m_4; m_56 = rt(e.m_36); m_60 = e.m_36->m_4; m_4 = e.c.d(); } }
// as ._ZN11CC_00d7ff581aERK11Ev_00d7ff58 00d7ff58
