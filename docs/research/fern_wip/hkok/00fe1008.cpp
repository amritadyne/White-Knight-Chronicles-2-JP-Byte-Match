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
struct Cd { const struct Sh* m_0; u32 m_4, m_8, m_12; }; struct Sh { u32 z[3]; int m_12; }; struct Co { u32 z; float m_4; }; struct In; typedef void (*Fp)(const Cd& a, const Cd& b, const In& i, Co& c, void* s); struct Fe { Fp f0, f1, f2, f3, f4; }; struct Di { const Fe& ge(int a, int b) const { return m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe m_2464[4]; }; struct Dp { const Di* v; const Di* operator->() const { return v; } }; struct In { Dp m_0; }; struct Bh { u32 z; u8 y; s8 m_5; }; static inline const Cd* ow(const Bh* h) { return (const Cd*)((const char*)h + h->m_5); } struct Fi { virtual ~Fi(); virtual void a(); virtual void b(); virtual hkBool en(const Cd& a, const Cd& b) const; }; struct Wc { virtual float ad(const Bh* h, int i); Fi* m_4; Co* m_8; const Cd* m_12; int m_16; u32 z[3]; In m_32; }; float Wc::ad(const Bh* h, int i) { const Cd* c = ow(h); const Sh* s = c->m_0; if (s && c != m_12) { if (m_4->en(*m_12, *c)) { Fp fn = m_32.m_0->ge(m_16, s->m_12).f3; fn(*m_12, *c, m_32, *m_8, 0); } } return m_8->m_4; }
// as ._ZN2Wc2adEPK2Bhi 00fe1008
