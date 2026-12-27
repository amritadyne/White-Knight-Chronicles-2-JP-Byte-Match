// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f23a70 { char m_bool; hkBool_00f23a70() {} hkBool_00f23a70(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f23a70 { int m_finishing; };
struct hkThreadMemory_00f23a70 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f23a70* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f23a70 {  virtual ~hkBaseObject_00f23a70() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f23a70 : hkBaseObject_00f23a70 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f23a70() { m_referenceCount = 1; } 
    hkReferencedObject_00f23a70(hkFinishLoadedObjectFlag_00f23a70) {}
    virtual ~hkReferencedObject_00f23a70() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f23a70* b = static_cast<hkReferencedObject_00f23a70*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f23a70* b = static_cast<hkReferencedObject_00f23a70*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f23a70> struct hkArray_00f23a70 { T_00f23a70* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f23a70() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f23a70(hkFinishLoadedObjectFlag_00f23a70) {}
  ~hkArray_00f23a70() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f23a70), 24); }
  T_00f23a70& operator[](int i) { return m_data[i]; } const T_00f23a70& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f23a70* begin() { return m_data; }
  void pushBack(const T_00f23a70& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23a70)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
template<class T_00f23a70> struct At_00f23a70 { T_00f23a70* d; int n; int c; void pv(T_00f23a70 t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23a70)); d[n++] = t; } void ps(const T_00f23a70& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23a70)); const int i = n; T_00f23a70* e = &d[i]; n = i + 1; *e = t; } void pr(const T_00f23a70& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23a70)); d[n++] = t; } void pb(const T_00f23a70& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23a70)); d[n] = t; n++; } T_00f23a70& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23a70)); return d[n++]; } T_00f23a70& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f23a70)); T_00f23a70& r = d[n]; n++; return r; } }; struct Wo_00f23a70; struct Wc_00f23a70 { Wc_00f23a70() __asm__("fn_00e1f200"); u32 z[56]; static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f23a70* b = static_cast<hkReferencedObject_00f23a70*>(TM->allocateChunk(n, 22)); b->m_memSizeAndFlags = (u16)n; return b; } }; struct PS_00e6d448_00f23a70 : hkReferencedObject_00f23a70 { u32 z[14]; hkBool_00f23a70 m_64; PS_00e6d448_00f23a70(); virtual ~PS_00e6d448_00f23a70(); }; struct PC_00f23a70 : PS_00e6d448_00f23a70 { hkArray_00f23a70<u32> m_68; PC_00f23a70() {} virtual ~PC_00f23a70(); static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f23a70* b = static_cast<hkReferencedObject_00f23a70*>(TM->allocateChunk(n, 47)); b->m_memSizeAndFlags = (u16)n; return b; } }; struct Gt_00f23a70 { hkBool_00f23a70 m_0; u32 m_4; Gt_00f23a70() : m_0(false), m_4(0) {} void go(Wo_00f23a70& w, PC_00f23a70& s) __asm__("fn_00f35478"); }; struct PD_00f23a70 : hkReferencedObject_00f23a70 { Wc_00f23a70* m_8; At_00f23a70<PS_00e6d448_00f23a70*> m_12; void po(Wo_00f23a70* w, int f); }; extern "C" void fn_00e06e18(Wo_00f23a70& w, Wc_00f23a70& c); extern "C" void fn_00e097c8(Wo_00f23a70& w, At_00f23a70<PS_00e6d448_00f23a70*>& a);
void PD_00f23a70::po(Wo_00f23a70* w, int f) { if (!m_8) m_8 = new Wc_00f23a70; fn_00e06e18(*w, *m_8); fn_00e097c8(*w, m_12); if (f) { Gt_00f23a70 g; PC_00f23a70* s = new PC_00f23a70; g.go(*w, *s); s->m_64 = false; m_12.pv(s); } }
// as ._ZN11PD_00f23a702poEP11Wo_00f23a70i 00f23a70
