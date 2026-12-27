// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e4e014 { char m_bool; hkBool_00e4e014() {} hkBool_00e4e014(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e4e014 { int m_finishing; };
struct hkThreadMemory_00e4e014 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e4e014* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e4e014 {  virtual ~hkBaseObject_00e4e014() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e4e014 : hkBaseObject_00e4e014 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e4e014() { m_referenceCount = 1; } 
    hkReferencedObject_00e4e014(hkFinishLoadedObjectFlag_00e4e014) {}
    virtual ~hkReferencedObject_00e4e014() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e4e014* b = static_cast<hkReferencedObject_00e4e014*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e4e014* b = static_cast<hkReferencedObject_00e4e014*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e4e014> struct hkArray_00e4e014 { T_00e4e014* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e4e014() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e4e014(hkFinishLoadedObjectFlag_00e4e014) {}
  ~hkArray_00e4e014() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e4e014), 24); }
  T_00e4e014& operator[](int i) { return m_data[i]; } const T_00e4e014& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e4e014* begin() { return m_data; }
  void pushBack(const T_00e4e014& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e4e014)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Hd_00e4e014 { u8 z[5]; signed char m_5; }; struct Co_00e4e014 { u8 z[26]; signed char m_26; }; struct Cf_00e4e014 { unsigned long long a, b; }; struct C5_00e4e014 { Cf_00e4e014 c; u32 z[16]; }; struct Ds_00e4e014 { u8 z[6832]; signed char m_6832[12][10]; u8 y[8]; C5_00e4e014 m_6960[8]; const Cf_00e4e014& gc(int k) const { return m_6960[k].c; } }; struct In_00e4e014 { Ds_00e4e014* m_0; u32 z[19]; Cf_00e4e014 m_80; }; struct Wd_00e4e014 { u32 z[29]; In_00e4e014* m_116; }; struct Pr_00e4e014 { Hd_00e4e014* a; Hd_00e4e014* b; }; extern "C" void fn_00e370d0(Co_00e4e014* a, Co_00e4e014* b, In_00e4e014* i); struct EE_00e4e014 { u32 z[3]; Wd_00e4e014* m_12; void a(const Pr_00e4e014& p); }; static inline Co_00e4e014* ow(Hd_00e4e014* h) { return (Co_00e4e014*)((char*)h + h->m_5); }
void EE_00e4e014::a(const Pr_00e4e014& p) { Co_00e4e014* a = ow(p.a); Co_00e4e014* b = ow(p.b); In_00e4e014* i = m_12->m_116; Ds_00e4e014* d = i->m_0; const int k = d->m_6832[a->m_26][b->m_26]; if (k) { i->m_80 = d->m_6960[k].c; fn_00e370d0(a, b, i); } }
// as ._ZN11EE_00e4e0141aERK11Pr_00e4e014 00e4e014
