// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fe4ba8 { char m_bool; hkBool_00fe4ba8() {} hkBool_00fe4ba8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fe4ba8 { int m_finishing; };
struct hkThreadMemory_00fe4ba8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fe4ba8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fe4ba8 {  virtual ~hkBaseObject_00fe4ba8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fe4ba8 : hkBaseObject_00fe4ba8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fe4ba8() { m_referenceCount = 1; } 
    hkReferencedObject_00fe4ba8(hkFinishLoadedObjectFlag_00fe4ba8) {}
    virtual ~hkReferencedObject_00fe4ba8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fe4ba8* b = static_cast<hkReferencedObject_00fe4ba8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fe4ba8* b = static_cast<hkReferencedObject_00fe4ba8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fe4ba8> struct hkArray_00fe4ba8 { T_00fe4ba8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fe4ba8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fe4ba8(hkFinishLoadedObjectFlag_00fe4ba8) {}
  ~hkArray_00fe4ba8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fe4ba8), 24); }
  T_00fe4ba8& operator[](int i) { return m_data[i]; } const T_00fe4ba8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fe4ba8* begin() { return m_data; }
  void pushBack(const T_00fe4ba8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fe4ba8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Bv_00fe4ba8 { bool bad() const { return mi[0] > mx[0]; } u32 mi[3]; u8 a[4]; u32 mx[3]; u32 b; }; struct Co_00fe4ba8 { u32 z[4]; s8 m_off; u8 z1[7]; u8 m_type; u8 z2[7]; Bv_00fe4ba8 m_b; void* own() const { return (char*)this + m_off; } };
struct Ab_00fe4ba8 { V4 a, b; }; struct Ent_00fe4ba8; struct WO_00fe4ba8 { u32 z[29]; void* m_116; }; struct Ph_00fe4ba8 : hkReferencedObject_00fe4ba8 { virtual void p0(); virtual void p1(); virtual void p2(); virtual void calc(Ab_00fe4ba8& a); };
extern "C" { void fn_01057814(Ph_00fe4ba8* p, Ab_00fe4ba8& a); void fn_01057824(void* s, Ent_00fe4ba8** e, int n); } struct Me_00fe4ba8 : hkReferencedObject_00fe4ba8 { virtual void m0(); };
struct MD_00fe4ba8 : Me_00fe4ba8 { const hkArray_00fe4ba8<const Co_00fe4ba8*>* m_c; MD_00fe4ba8(const hkArray_00fe4ba8<const Co_00fe4ba8*>& c, WO_00fe4ba8* w); virtual void m1(); };
MD_00fe4ba8::MD_00fe4ba8(const hkArray_00fe4ba8<const Co_00fe4ba8*>& c, WO_00fe4ba8* w) : m_c(&c) { if (w) { for (int i = 0; i < m_c->m_size; i++) { const Co_00fe4ba8* k = (*m_c)[i]; if (k->m_b.bad()) { if (k->m_type == 1) { Ent_00fe4ba8* e = (Ent_00fe4ba8*)k->own(); fn_01057824(w->m_116, &e, 1); } else { Ph_00fe4ba8* p = (Ph_00fe4ba8*)k->own(); Ab_00fe4ba8 a; p->calc(a); fn_01057814(p, a); } } } } }
// as ._ZN11MD_00fe4ba8C1ERK16hkArray_00fe4ba8IPK11Co_00fe4ba8EP11WO_00fe4ba8 00fe4ba8
// as ._ZN11MD_00fe4ba8C2ERK16hkArray_00fe4ba8IPK11Co_00fe4ba8EP11WO_00fe4ba8 00fe4d28
