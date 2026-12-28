#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
struct En; struct Wo; struct Sm { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void rc(En** e, int n, Wo* w, int m); }; struct OQ { u32 z[6]; hkBool m_24; }; struct Op { u8 m_0; En* m_4; }; struct Wo { u32 z[2]; Sm* m_8; u32 z2[19]; OQ* m_88; u32 z3[11]; int m_136, m_140, m_144, m_148; hkBool m_152; int m_156, m_160; u32 y[11]; u8 x[2]; hkBool m_210; void ex() __asm__("fn_00e05df0"); void e2() __asm__("fn_00e05e24"); void q(const Op& o) __asm__("fn_00e05dc8"); void ul() { if (--m_144 == 0) { if (!m_152) { if (m_136) e2(); if (m_160 == 1 && m_140) ex(); } } } }; struct En { u32 z[2]; Wo* m_8; u32 z1; struct Is* m_16; u32 z2[53]; u8 m_232; __attribute__((always_inline)) void fw_up(); }; extern "C" void fn_00e23cf8(En** e, int n, Wo* w); extern "C" hkBool fn_00df2b80(u32 e); extern "C" void fn_00df2d68(u32 e); extern "C" void fn_00e381d0(Wo& w, u32 e);
inline void En::fw_up()  { Wo* w = m_8;  if (w) { if (w->m_144) { Op o; o.m_0 = 22; o.m_4 = this; w->q(o); return; } w->m_144++; En* l = this; w->m_8->rc(&l, 1, w, 7); if (m_16) fn_00e23cf8(&l, 1, w); if (!fn_00df2b80((u32)this)) { if (w->m_210 && m_232 != 5) fn_00df2d68((u32)this); fn_00e381d0(*w, (u32)this); } if (w->m_88) w->m_88->m_24 = true; w->ul(); } }
void f(u32 self) { ((En*)self)->fw_up(); }
// as ._Z1fj 00df71d0
