// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dafa18 { char m_bool; hkBool_00dafa18() {} hkBool_00dafa18(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dafa18 { int m_finishing; };
struct hkThreadMemory_00dafa18 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dafa18* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dafa18 { hkBaseObject_00dafa18() {} virtual ~hkBaseObject_00dafa18() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dafa18 : hkBaseObject_00dafa18 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dafa18() { m_referenceCount = 1; } 
    hkReferencedObject_00dafa18(hkFinishLoadedObjectFlag_00dafa18) {}
    virtual ~hkReferencedObject_00dafa18() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dafa18* b = static_cast<hkReferencedObject_00dafa18*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dafa18* b = static_cast<hkReferencedObject_00dafa18*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dafa18> struct hkArray_00dafa18 { T_00dafa18* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dafa18() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dafa18(hkFinishLoadedObjectFlag_00dafa18) {}
  ~hkArray_00dafa18() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dafa18), 24); }
  T_00dafa18& operator[](int i) { return m_data[i]; } const T_00dafa18& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dafa18* begin() { return m_data; }
  void pushBack(const T_00dafa18& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dafa18)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dafa18 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Mg_00dafa18; struct C0_00dafa18 : hkReferencedObject_00dafa18 { Mg_00dafa18* m_8; C0_00dafa18(Mg_00dafa18* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dafa18* b = static_cast<hkReferencedObject_00dafa18*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1_00dafa18 : C0_00dafa18 { C1_00dafa18(Mg_00dafa18* m) : C0_00dafa18(m) {} virtual void a1(); }; struct Cd_00dafa18 { const char* m_0; }; struct A3_00dafa18 { void* d; int n; int c; A3_00dafa18() : d(0), n(0), c(0x80000000) {} };extern "C" void fn_00e7c0b8(A3_00dafa18& a); struct LA_00dafa18 : C0_00dafa18 { const void* m_12; hkV_00dafa18 m_16, m_32; A3_00dafa18 m_48; LA_00dafa18(const Cd_00dafa18& b, Mg_00dafa18* m) : C0_00dafa18(m) { m_12 = b.m_0; m_16.zero(); m_32.zero(); fn_00e7c0b8(m_48); } virtual void s0(); }; struct LB_00dafa18 : LA_00dafa18 { LB_00dafa18(const Cd_00dafa18& b, Mg_00dafa18* m) : LA_00dafa18(b, m) {} virtual void s0(); }; struct LC_00dafa18 : LB_00dafa18 { LC_00dafa18(const Cd_00dafa18& b, Mg_00dafa18* m) : LB_00dafa18(b, m) {} virtual void s0(); };
void* f_00dafa18(void*, const void*, const Cd_00dafa18& b, Mg_00dafa18* m) { return new LC_00dafa18(b, m); }
// as ._Z10f_00dafa18PvPKvRK11Cd_00dafa18P11Mg_00dafa18 00dafa18
