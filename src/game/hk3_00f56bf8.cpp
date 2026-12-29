#include "wkc2.h"
#include <altivec.h>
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
struct Mo { u8 z[224]; }; extern "C" float fn_010571a4(const void* m); struct Ch { u8 z[32]; signed char m_32; }; struct Ve { u32 z[6]; const char* m_24; const Ch* m_28; }; struct Wi { u32 z[9]; void* m_36; u32 y[8]; float m_72, m_76, m_80; u32 x[3]; }; struct W1 { float z[8]; volatile float m_32; float y[3]; }; struct S1 { float s, dc, dr; }; struct SU { u32 z[2]; W1* m_8; u32 y[2]; S1* m_20; void cf(float dt, const Ve& v, const Wi* w, float* o); };
void SU::cf(float dt, const Ve& v, const Wi* w, float* o) { const float m = fn_010571a4(v.m_24 + 224); for (int i = 0; i < v.m_28->m_32; i++) {  if (w[i].m_36 == 0) { o[i] = 0.0f; } else { const W1& a = m_8[i]; const float& c = w[i].m_76; float x = (a.m_32 - w[i].m_72) * m_20[i].s * w[i].m_80; float d; if (0.0f > c) d = m_20[i].dc; else d = m_20[i].dr; o[i] = m * (x - d * c); } } }
// as ._ZN2SU2cfEfRK2VePK2WiPf 00f56bf8