// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl; struct En { u8 z[200]; void* m_200; u8 y[28]; u8 m_232; }; struct Cl { u32 z[4]; signed char m_16; En* ow() const { return (En*)((char*)this + m_16); } }; struct Pr { void* a; Cl* b; }; struct Bd { u32 z[4]; u32 m_16; }; struct Wo; struct BP; extern "C" { hkArray<Pr>& fn_00e85e64(u32& a); void fn_00e813e8(BP& b, void* a); void fn_00e81c60(Wo& w, void* a); void* fn_00e36d70(void* a, void* b, void* c); } struct Wo { void rm(En* e, BP* b, int t); };
void Wo::rm(En* e, BP* b, int t) { hkArray<Pr>& a = fn_00e85e64(*(u32*)((char*)e + 16)); for (int i = 0; i < a.getSize(); i++) { Pr& p = a[i]; En* o = p.b->ow(); if (o->m_232 == 5) { void* q = p.a; fn_00e813e8(*b, q); fn_00e81c60(*this, q); } else if (t == 5) { if (fn_00e36d70(p.a, e->m_200, o->m_200) == e->m_200) { void* q = p.a; fn_00e813e8(*(BP*)((char*)o->m_200 + 84), q); fn_00e81c60(*this, q); } } } }
// as ._ZN2Wo2rmEP2EnP2BPi 00e3f3b8
