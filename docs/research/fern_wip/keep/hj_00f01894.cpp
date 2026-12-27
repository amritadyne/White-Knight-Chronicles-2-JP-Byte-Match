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
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Co_; struct Cd { virtual ~Cd(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int ty() const; }; struct Wo; struct En { u32 z[2]; Wo* m_8; u32 y; u32 m_16; }; struct Wo { u32 z[34]; int m_136, m_140, m_144; u32 y; hkBool m_152; u32 x; int m_160; void cd(En* a, En* b) __asm__("fn_00e07a30"); void a1() __asm__("fn_00e05df0"); void a2() __asm__("fn_00e05e24"); void lk() { m_144++; } void ul() { if (--m_144 == 0 && !m_152.m_bool) { if (m_136) a2(); if (1 == m_160 && m_140) a1(); } } }; struct Cc { u32 z[2]; Wo* m_8; Cd* m_12; u32 y; En* m_20; En* m_24; }; struct Fl { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual hkBool ok(const void* a, const void* b); }; struct CF { u32 z[15]; Fl* m_60; int ad2(En* a, En* b) __asm__("fn_00f01cb0"); void ad(Cc* c); void in(En* a, En* b, Cc* c) { if (ad2(a, b) <= 0) { if (!m_60 || m_60->ok(&a->m_16, &b->m_16).m_bool) { Wo* w = a->m_8; if (w) { w->cd(a, b); w->lk(); w->ul(); } } } } void i2(En& a, En& b) { if (ad2(&a, &b) <= 0) { if (!m_60 || m_60->ok(&a.m_16, &b.m_16).m_bool) { Wo* w = a.m_8; if (w) { w->lk(); w->cd(&a, &b); w->ul(); } } } } };
void CF::ad(Cc* c) { __typeof__(c->m_24) b441 = c->m_24; __typeof__(b441) b995 = c->m_24; if (c && 11 != c->m_12->ty()) { in(c->m_20, b995, c); } }
// as ._ZN2CF2adEP2Cc 00f01894