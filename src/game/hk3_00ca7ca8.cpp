// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca7ca8 { char m_bool; hkBool_00ca7ca8() {} hkBool_00ca7ca8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca7ca8 { int m_finishing; };
struct hkThreadMemory_00ca7ca8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca7ca8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca7ca8 {  virtual ~hkBaseObject_00ca7ca8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca7ca8 : hkBaseObject_00ca7ca8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca7ca8() { m_referenceCount = 1; } 
    hkReferencedObject_00ca7ca8(hkFinishLoadedObjectFlag_00ca7ca8) {}
    virtual ~hkReferencedObject_00ca7ca8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca7ca8* b = static_cast<hkReferencedObject_00ca7ca8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca7ca8* b = static_cast<hkReferencedObject_00ca7ca8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca7ca8> struct hkArray_00ca7ca8 { T_00ca7ca8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca7ca8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca7ca8(hkFinishLoadedObjectFlag_00ca7ca8) {}
  ~hkArray_00ca7ca8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca7ca8), 24); }
  T_00ca7ca8& operator[](int i) { return m_data[i]; } const T_00ca7ca8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca7ca8* begin() { return m_data; }
  void pushBack(const T_00ca7ca8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca7ca8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Cl { C0 = 0, C22 = 22, C24 = 24, CM = 255 }; struct Me_00ca7ca8 { virtual void v0(); virtual void v1(); virtual void ar(void** p, int n, int sz, Cl cl); virtual void fr(void** p, int n, int sz, Cl cl); virtual void* al(int n, Cl cl); virtual void de(void* p, int n, Cl); }; struct Fe_00ca7ca8 { Fe_00ca7ca8* m_n; }; struct Fl_00ca7ca8 { Fe_00ca7ca8* m_0; int m_4; Fe_00ca7ca8* get() { Fe_00ca7ca8* p = m_0; if (p) { m_4--; m_0 = p->m_n; } return p; } void put(void* q) { Fe_00ca7ca8* p = (Fe_00ca7ca8*)q; m_4++; p->m_n = m_0; m_0 = p; } }; struct Tk_00ca7ca8 { u32 a; Me_00ca7ca8* m_4; u32 z[7]; int m_36; Fl_00ca7ca8 m_40[17]; int m_176[17]; void dc(void* p, int n, Cl k) __asm__("fn_00c8f930"); void fu(int r, void* p, Cl cl) __asm__("fn_00c8e590"); void fe(int r, void* p, Cl cl) { if (m_40[r].m_4 >= m_36) fu(r, p, cl); else m_40[r].put(p); } } ; template <class T_00ca7ca8> struct Aq_00ca7ca8 { T_00ca7ca8* d; int n; int c; void rl() { if (c >= 0) ((Tk_00ca7ca8*)TM)->dc(d, (c & 0x3fffffff) * sizeof(T_00ca7ca8), C24); } void cd() { rl(); d = 0; n = 0; c = (c & 0x40000000) | 0x80000000; } ~Aq_00ca7ca8() { rl(); } }; struct Tr_00ca7ca8 { int m_0, m_4; Aq_00ca7ca8<void*> m_8; ~Tr_00ca7ca8() { Aq_00ca7ca8<void*>& a = m_8; for (int i = 0; i < a.n; i++) ((Tk_00ca7ca8*)TM)->dc(a.d[i], m_0, (Cl)1); a.cd(); m_4 = m_0; } void operator delete(void* p) { ((Tk_00ca7ca8*)TM)->fe(2, p, C22); } }; struct Sw_00ca7ca8 : hkReferencedObject_00ca7ca8 { virtual ~Sw_00ca7ca8() {} virtual void s1(); }; struct Wr_00ca7ca8 : Sw_00ca7ca8 { Tr_00ca7ca8* m_8; u32 m_12; int m_16; virtual ~Wr_00ca7ca8(); }; Wr_00ca7ca8::~Wr_00ca7ca8() { if (m_16 == 1) delete m_8; }
// as ._ZN11Wr_00ca7ca8D1Ev 00ca7ca8
