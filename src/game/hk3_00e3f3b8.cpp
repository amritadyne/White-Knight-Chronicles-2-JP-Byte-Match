// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e3f3b8 { char m_bool; hkBool_00e3f3b8() {} hkBool_00e3f3b8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e3f3b8 { int m_finishing; };
struct hkThreadMemory_00e3f3b8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e3f3b8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e3f3b8 {  virtual ~hkBaseObject_00e3f3b8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e3f3b8 : hkBaseObject_00e3f3b8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e3f3b8() { m_referenceCount = 1; } 
    hkReferencedObject_00e3f3b8(hkFinishLoadedObjectFlag_00e3f3b8) {}
    virtual ~hkReferencedObject_00e3f3b8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e3f3b8* b = static_cast<hkReferencedObject_00e3f3b8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e3f3b8* b = static_cast<hkReferencedObject_00e3f3b8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e3f3b8> struct hkArray_00e3f3b8 { T_00e3f3b8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e3f3b8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e3f3b8(hkFinishLoadedObjectFlag_00e3f3b8) {}
  ~hkArray_00e3f3b8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e3f3b8), 24); }
  T_00e3f3b8& operator[](int i) { return m_data[i]; } const T_00e3f3b8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e3f3b8* begin() { return m_data; }
  void pushBack(const T_00e3f3b8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e3f3b8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00e3f3b8; struct En_00e3f3b8 { u8 z[200]; void* m_200; u8 y[28]; u8 m_232; }; struct Cl_00e3f3b8 { u32 z[4]; signed char m_16; En_00e3f3b8* ow() const { return (En_00e3f3b8*)((char*)this + m_16); } }; struct Pr_00e3f3b8 { void* a; Cl_00e3f3b8* b; }; struct Bd_00e3f3b8 { u32 z[4]; u32 m_16; }; struct Wo_00e3f3b8; struct BP_00e3f3b8; extern "C" { hkArray_00e3f3b8<Pr_00e3f3b8>& fn_00e85e64(u32& a); void fn_00e813e8(BP_00e3f3b8& b, void* a); void fn_00e81c60(Wo_00e3f3b8& w, void* a); void* fn_00e36d70(void* a, void* b, void* c); } struct Wo_00e3f3b8 { void rm(En_00e3f3b8* e, BP_00e3f3b8* b, int t); };
void Wo_00e3f3b8::rm(En_00e3f3b8* e, BP_00e3f3b8* b, int t) { hkArray_00e3f3b8<Pr_00e3f3b8>& a = fn_00e85e64(*(u32*)((char*)e + 16)); for (int i = 0; i < a.getSize(); i++) { Pr_00e3f3b8& p = a[i]; En_00e3f3b8* o = p.b->ow(); if (o->m_232 == 5) { void* q = p.a; fn_00e813e8(*b, q); fn_00e81c60(*this, q); } else if (t == 5) { if (fn_00e36d70(p.a, e->m_200, o->m_200) == e->m_200) { void* q = p.a; fn_00e813e8(*(BP_00e3f3b8*)((char*)o->m_200 + 84), q); fn_00e81c60(*this, q); } } } }
// as ._ZN11Wo_00e3f3b82rmEP11En_00e3f3b8P11BP_00e3f3b8i 00e3f3b8
