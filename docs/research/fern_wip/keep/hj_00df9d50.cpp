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
struct Mo { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); virtual void sp(const V4& p, const V4& r); u32 m_4; u8 m_8; }; struct En; struct Op { u8 m_0; Op(u8 k) : m_0(k) {} Op() {} }; struct Op1 : Op { En* m_4; Op1(En* e) : Op(22), m_4(e) {} }; struct Op2 : Op { En* m_4; V4* m_8; Op2(En* e, const V4& p, const V4& r) : Op(24), m_4(e) { m_8 = (V4*)TM->allocateChunk(32, 4); m_8[0] = p; m_8[1] = r; } };  struct Si { virtual void t0(); virtual void t1(); virtual void t2(); virtual void t3(); virtual void t4(); virtual void t5(); virtual void t6(); virtual void t7(); virtual void t8(); virtual void up(En** e, int n, void* w, int k); }; struct Mt { u32 z[6]; bool m_24; }; struct Wd { u32 z[2]; Si* m_8; u32 y[19]; Mt* m_88; u32 x[11]; int m_136, m_140, m_144; u32 m_148; hkBool m_152; int m_156, m_160; u32 v[11]; u8 m_208, m_209; hkBool m_210; void q(const Op& o) __asm__("fn_00e05dc8"); void pa() __asm__("fn_00e05e24"); void pb() __asm__("fn_00e05df0"); void ac(En* e) __asm__("fn_00e381d0"); void lk() { m_144++; } void ul() { if (--m_144 == 0 && !m_152) { if (m_136) pa(); if (m_160 == 1 && m_140) pb(); } } }; extern "C" void fn_00e23cf8(En** e, int n, Wd* w); struct En { u32 z[2]; Wd* m_8; u32 y; void* m_16; u32 x[51]; Mo m_224; u8 m_232_; hkBool fx() const __asm__("fn_00df2b80"); bool ky() const { return m_224.m_8 == 5; } hkBool kz() const { return m_224.m_8 == 5; } void de() __asm__("fn_00df2d68"); void sp(const V4& p, const V4& r); };
void En::sp(const V4& p, const V4& r) { if (m_8 && m_8->m_144) { Op2 o(this, p, r); m_8->q(o); return; } ((Mo*)((char*)this + 224))->sp(p, r); Wd* w = m_8; if (w) { if (w->m_144) { Op1 o(this); w->q(o); return; } w->lk(); En* e = this; w->m_8->up(&e, 1, w, 7); if (m_16) fn_00e23cf8(&e, 1, w); if (!fx()) { if (w->m_210 && !ky()) de(); w->ac(this); } if (w->m_88) w->m_88->m_24 = true; w->ul(); } }
// as ._ZN2En2spERKU8__vectorfS1_ 00df9d50