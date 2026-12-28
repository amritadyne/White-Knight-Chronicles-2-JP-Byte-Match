#include "wkc2.h"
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
struct Rr { void ar() __asm__("fn_00c91ca4"); void rr() __asm__("fn_00c922e8"); }; struct Sh : Rr { u32 z; }; struct SP; struct Op { u8 t; SP* a; Sh* b; }; struct Wo { u32 z[34]; int m_136, m_140, m_144; u32 y; hkBool m_152; u32 x; int m_160; void rm(SP& p) __asm__("fn_00e4223c"); void ad(SP& p) __asm__("fn_00e425a4"); void up(SP& p) __asm__("fn_00e3b040"); void qu(const Op& o) __asm__("fn_00e05dc8"); void a1() __asm__("fn_00e05df0"); void a2() __asm__("fn_00e05e24"); void lk() { m_144++; } void ul() { if (--m_144 == 0 && !m_152.m_bool) { if (m_136) a2(); if (m_160 == 1 && m_140) a1(); } } }; enum Re { PP_, DN_ }; struct SP { u32 z[2]; Wo* m_8; u32 y; Sh* m_16; void ua() __asm__("fn_00e02048"); Re ss(Sh* s); };
Re SP::ss(Sh* s) { if (m_8) { if (m_8->m_144) { Op o; o.t = 5; o.a = this; o.b = s; m_8->qu(o); return PP_; } m_8->lk(); m_8->rm(*this); } s->ar(); if (m_16) m_16->rr(); m_16 = s; if (m_8) m_8->up(*this); ua(); m_16 = s; if (m_8) { m_8->ad(*this); m_8->ul(); } return DN_; m_16 = s; }
// as ._ZN2SP2ssEP2Sh 00e02f50