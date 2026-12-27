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
template<class T> struct At { T* d; int n; int c; void pv(T t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void ps(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); const int i = n; T* e = &d[i]; n = i + 1; *e = t; } void pr(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = t; n++; } T& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); return d[n++]; } T& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T& r = d[n]; n++; return r; } }; struct Wo; struct Wc { Wc() __asm__("fn_00e1f200"); u32 z[56]; static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 22)); b->m_memSizeAndFlags = (u16)n; return b; } }; struct PS_00e6d448 : hkReferencedObject { u32 z[14]; hkBool m_64; PS_00e6d448(); virtual ~PS_00e6d448(); }; struct PC : PS_00e6d448 { hkArray<u32> m_68; PC() {} virtual ~PC(); static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 47)); b->m_memSizeAndFlags = (u16)n; return b; } }; struct Gt { hkBool m_0; u32 m_4; Gt() : m_0(false), m_4(0) {} void go(Wo& w, PC& s) __asm__("fn_00f35478"); }; struct PD : hkReferencedObject { Wc* m_8; At<PS_00e6d448*> m_12; void po(Wo* w, int f); }; extern "C" void fn_00e06e18(Wo& w, Wc& c); extern "C" void fn_00e097c8(Wo& w, At<PS_00e6d448*>& a);
void PD::po(Wo* w, int f) { if (!m_8) m_8 = new Wc; fn_00e06e18(*w, *m_8); fn_00e097c8(*w, m_12); if (f) { Gt g; PC* s = new PC; g.go(*w, *s); s->m_64 = false; m_12.pv(s); } }
// as ._ZN2PD2poEP2Woi 00f23a70
