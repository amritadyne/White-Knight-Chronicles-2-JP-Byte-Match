// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dcc3e8 { char m_bool; hkBool_00dcc3e8() {} hkBool_00dcc3e8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dcc3e8 { int m_finishing; };
struct hkThreadMemory_00dcc3e8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dcc3e8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dcc3e8 { hkBaseObject_00dcc3e8() { }  hkBaseObject_00dcc3e8(int) {} virtual ~hkBaseObject_00dcc3e8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dcc3e8 : hkBaseObject_00dcc3e8 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dcc3e8() : m_referenceCount(1) {} hkReferencedObject_00dcc3e8(const hkReferencedObject_00dcc3e8&) { m_referenceCount = 1; }
    hkReferencedObject_00dcc3e8(hkFinishLoadedObjectFlag_00dcc3e8) {}
    virtual ~hkReferencedObject_00dcc3e8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dcc3e8* b = static_cast<hkReferencedObject_00dcc3e8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dcc3e8* b = static_cast<hkReferencedObject_00dcc3e8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dcc3e8> struct hkArray_00dcc3e8 { T_00dcc3e8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dcc3e8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dcc3e8(hkFinishLoadedObjectFlag_00dcc3e8) {}
  ~hkArray_00dcc3e8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dcc3e8), 24); }
  T_00dcc3e8& operator[](int i) { return m_data[i]; } const T_00dcc3e8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dcc3e8* begin() { return m_data; }
  void pushBack(const T_00dcc3e8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dcc3e8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00dcc3e8 { u32 z[3]; int m_12; const Sh_00dcc3e8* m_16; }; struct Cd_00dcc3e8 { const Sh_00dcc3e8* m_0; u32 m_4; const void* m_8; const Cd_00dcc3e8* m_12; }; struct In_00dcc3e8; struct Mg_00dcc3e8; typedef void* (*Fp)(const Cd_00dcc3e8& a, const Cd_00dcc3e8& b, const In_00dcc3e8& i, Mg_00dcc3e8* m); struct Fe_00dcc3e8 { Fp f[5]; }; struct Di_00dcc3e8 { u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dcc3e8 m_2464[4]; void* ne(const Cd_00dcc3e8& a, const Cd_00dcc3e8& b, const In_00dcc3e8& i, Mg_00dcc3e8* m) const; }; struct In_00dcc3e8 { const Di_00dcc3e8* m_0; u32 z[19]; u32 m_80; }; inline void* Di_00dcc3e8::ne(const Cd_00dcc3e8& a, const Cd_00dcc3e8& b, const In_00dcc3e8& i, Mg_00dcc3e8* m) const { const int x = a.m_0->m_12; const int y = b.m_0->m_12; const int t = i.m_80 ? m_1440[x][y] : m_416[x][y]; return m_2464[t].f[0](a, b, i, m); } struct CA_00dcc3e8 : hkReferencedObject_00dcc3e8 { Mg_00dcc3e8* m_8; CA_00dcc3e8(Mg_00dcc3e8* m) : m_8(m) {} virtual ~CA_00dcc3e8(); }; struct BA_00dcc3e8 : CA_00dcc3e8 { void* m_12; void* m_16; BA_00dcc3e8(const Cd_00dcc3e8& a, const Cd_00dcc3e8& b, const In_00dcc3e8& i, Mg_00dcc3e8* m); virtual ~BA_00dcc3e8(); }; 
BA_00dcc3e8::BA_00dcc3e8(const Cd_00dcc3e8& a, const Cd_00dcc3e8& b, const In_00dcc3e8& i, Mg_00dcc3e8* m) : CA_00dcc3e8(m) { Cd_00dcc3e8 c; c.m_8 = a.m_8; c.m_12 = &a; c.m_0 = a.m_0->m_16; c.m_4 = (u32)-1; m_12 = i.m_0->ne(c, b, i, m); m_16 = 0; }
// as ._ZN11BA_00dcc3e8C1ERK11Cd_00dcc3e8S2_RK11In_00dcc3e8P11Mg_00dcc3e8 00dcc3e8
