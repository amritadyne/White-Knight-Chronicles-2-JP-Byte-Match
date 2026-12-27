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
struct Cb { u32 z; }; struct Sh; struct Ca { u32 z[5]; Cb m_20; }; struct Ph { u32 z[4]; Ca m_16; }; struct Op { u8 m_0; Ph* a; Ph* b; u32 z[1]; Op(Ph* x, Ph* y) : m_0(19), a(x), b(y) {} }; struct Pr { Cb* a; Cb* b; }; struct Bp { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); virtual void s15(); virtual void s16(); virtual void s17(); virtual void s18(); virtual void s19(); virtual bool ov(const Cb* a, const Cb* b) const; }; struct F1 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual hkBool en(const Ca& a, const Ca& b) const; u32 z; }; struct F2 { virtual ~F2(); }; struct Ft : F1 { F2 m_8; }; struct Dl { void ad(Pr* p, int n, const void* f) __asm__("fn_01056c54"); }; struct Qu; extern "C" { void fn_00e3c820(Qu* q, const Op& o); int fn_00e80fb4(const Ca& a, const Ca& b); } struct Wc { u32 z[21]; Bp* m_84; u32 y[2]; Dl* m_96; u32 x[5]; Ft* m_120; u32 w[2]; Qu* m_132; u32 v[2]; int m_144; void ap(Ph* a, Ph* b); }; void Wc::ap(Ph* a, Ph* b) {  if (m_144) { Op o(a, b); fn_00e3c820(m_132, o); return; } Pr p; if (m_84->ov(&a->m_16.m_20, &b->m_16.m_20)) { if (m_120->en(a->m_16, b->m_16)) { if (!fn_00e80fb4(a->m_16, b->m_16)) {  p.a = &a->m_16.m_20; p.b = &b->m_16.m_20; m_96->ad(&p, 1, m_120 ? &m_120->m_8 : 0); } } } }
// as ._ZN2Wc2apEP2PhS1_ 00e07a30
