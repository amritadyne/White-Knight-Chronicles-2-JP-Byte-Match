// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db5dcc { char m_bool; hkBool_00db5dcc() {} hkBool_00db5dcc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db5dcc { int m_finishing; };
struct hkThreadMemory_00db5dcc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db5dcc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db5dcc { hkBaseObject_00db5dcc() {} virtual ~hkBaseObject_00db5dcc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00db5dcc : hkBaseObject_00db5dcc {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00db5dcc() { m_referenceCount = 1; } 
    hkReferencedObject_00db5dcc(hkFinishLoadedObjectFlag_00db5dcc) {}
    virtual ~hkReferencedObject_00db5dcc() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db5dcc* b = static_cast<hkReferencedObject_00db5dcc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db5dcc* b = static_cast<hkReferencedObject_00db5dcc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db5dcc> struct hkArray_00db5dcc { T_00db5dcc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db5dcc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db5dcc(hkFinishLoadedObjectFlag_00db5dcc) {}
  ~hkArray_00db5dcc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db5dcc), 24); }
  T_00db5dcc& operator[](int i) { return m_data[i]; } const T_00db5dcc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db5dcc* begin() { return m_data; }
  void pushBack(const T_00db5dcc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db5dcc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mg_00db5dcc; struct C0_00db5dcc : hkReferencedObject_00db5dcc { Mg_00db5dcc* m_8; C0_00db5dcc(Mg_00db5dcc* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db5dcc* b = static_cast<hkReferencedObject_00db5dcc*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1_00db5dcc : C0_00db5dcc { C1_00db5dcc(Mg_00db5dcc* m) : C0_00db5dcc(m) {} virtual void a1(); }; struct C2_00db5dcc : C1_00db5dcc { C2_00db5dcc(Mg_00db5dcc* m) : C1_00db5dcc(m) {} virtual void a2(); }; struct C3_00db5dcc : C2_00db5dcc { C3_00db5dcc(Mg_00db5dcc* m) : C2_00db5dcc(m) {} virtual void a3(); }; struct Cd_00db5dcc { const char* m_0; };extern "C" void fn_00eddd60(const void* v, void* o); struct ST_00db5dcc : C1_00db5dcc { u16 m_12, m_14, m_16; u32 m_20[5]; ST_00db5dcc(const Cd_00db5dcc& a, const Cd_00db5dcc& b, Mg_00db5dcc* m) : C1_00db5dcc(m) { m_12 = 0xffff; m_14 = 0xffff; m_16 = 0xffff; fn_00eddd60(a.m_0 + 32, m_20); } virtual void s0(); }; struct SU_00db5dcc : ST_00db5dcc { SU_00db5dcc(const Cd_00db5dcc& a, const Cd_00db5dcc& b, Mg_00db5dcc* m) : ST_00db5dcc(a, b, m) {} virtual void s0(); };
void* f_00db5dcc(const Cd_00db5dcc& a, const Cd_00db5dcc& b, const void*, Mg_00db5dcc* m) { return new SU_00db5dcc(a, b, m); }
// as ._Z10f_00db5dccRK11Cd_00db5dccS1_PKvP11Mg_00db5dcc 00db5dcc
