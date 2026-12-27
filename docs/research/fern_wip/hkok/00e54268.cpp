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
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0 : hkBaseObject { virtual ~hkReferencedObject_L0() {} }; struct hkReferencedObject_L1 : hkReferencedObject_L0 { virtual ~hkReferencedObject_L1() {} }; struct hkReferencedObject : hkReferencedObject_L1 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct Bo { u8 z[42]; signed char m_42; }; struct Cd { u8 z[16]; signed char m_16; Bo* ow() const { return (Bo*)((char*)this + m_16); } }; struct Qp { u32 a, b; u16 p; u16 q[3]; }; struct Qu { u64 a[6]; Qp m_48; u32 y[4]; }; struct Di { u8 z[6832]; signed char m_q[12][10]; u8 y[8]; Qu m_u[8]; int gq(const Bo* a, const Bo* b) const { return m_q[a->m_42][b->m_42]; } u16 pr(int q) const { return ((const Qp&)m_u[q].m_48).p; } }; struct Wo { u32 z[31]; const Di* m_124; }; struct Ci : hkReferencedObject { u32 m_8; void* m_12; u32 m_16; Bo* m_20; Bo* m_24; u32 z[6]; Ci(int k) __asm__("fn_00dea0f0"); virtual ~Ci(); void sp(int p) __asm__("fn_00dea300"); }; struct GC : hkReferencedObject { u32 z[10]; GC(Ci* c, Bo* a, Bo* b) __asm__("fn_00e64d50"); virtual ~GC(); }; struct Cb : hkReferencedObject { int m_8; Cb(int k) : m_8(k) {} }; struct CM : Cb { Wo* m_12; u16 m_16, m_18; GC m_20; Ci m_68; int m_120; u32 m_124; CM(Wo* w, Bo* a, Bo* b) : Cb(0), m_20(&m_68, a, b), m_68(1) { m_68.m_12 = &m_20; m_68.m_20 = a; m_68.m_24 = b; m_12 = w; m_18 = 0; m_16 = 0; m_20.m_memSizeAndFlags = 0; m_68.m_memSizeAndFlags = 0; m_120 = -1; const Di* d = w->m_124; m_68.sp(d->pr(d->gq(a, b))); } virtual ~CM(); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = (hkReferencedObject*)TM->allocateChunk(n, 35); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Fa : hkReferencedObject { Wo* m_8; CM* cr(Cd* a, Cd* b); };
CM* Fa::cr(Cd* ca, Cd* cb) { Bo* a = ca->ow(); Bo* b = cb->ow(); CM* m = new CM(m_8, a, b); return m; }
// as ._ZN2Fa2crEP2CdS1_ 00e54268