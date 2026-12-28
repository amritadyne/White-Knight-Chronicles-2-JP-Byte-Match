// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fe1840_00fe1840 { char m_bool; hkBool_00fe1840_00fe1840() {} hkBool_00fe1840_00fe1840(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fe1840_00fe1840 { int m_finishing; };
struct hkThreadMemory_00fe1840_00fe1840 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fe1840_00fe1840* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fe1840_00fe1840 { hkBaseObject_00fe1840_00fe1840() { }  hkBaseObject_00fe1840_00fe1840(int) {} virtual ~hkBaseObject_00fe1840_00fe1840() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fe1840_00fe1840 : hkBaseObject_00fe1840_00fe1840 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fe1840_00fe1840() { m_referenceCount = 1; } 
    hkReferencedObject_00fe1840_00fe1840(hkFinishLoadedObjectFlag_00fe1840_00fe1840) {}
    virtual ~hkReferencedObject_00fe1840_00fe1840() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fe1840_00fe1840* b = static_cast<hkReferencedObject_00fe1840_00fe1840*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fe1840_00fe1840* b = static_cast<hkReferencedObject_00fe1840_00fe1840*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fe1840_00fe1840> struct hkArray_00fe1840_00fe1840 { T_00fe1840_00fe1840* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fe1840_00fe1840() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fe1840_00fe1840(hkFinishLoadedObjectFlag_00fe1840_00fe1840) {}
  ~hkArray_00fe1840_00fe1840() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fe1840_00fe1840), 24); }
  T_00fe1840_00fe1840& operator[](int i) { return m_data[i]; } const T_00fe1840_00fe1840& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fe1840_00fe1840* begin() { return m_data; }
  void pushBack(const T_00fe1840_00fe1840& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fe1840_00fe1840)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00fe1910(); void fn_00fe166c(); void fn_00fe2568(); void fn_00fe3e58(); void fn_00fe4888(); void fn_00fe3908(); void fn_00fe1e20(); void fn_00fe1f34(); void fn_00fe2840(); void fn_00fe29ec(); extern const u32 lbl_0129c460[]; } typedef void (*Fp)(); extern Fp g_t[8] __asm__("lbl_0157f430"); struct Hs_00fe1840_00fe1840 { Fp* p; int n; Fp a, b; }; extern "C" void fn_01057794(void* q, int k, Hs_00fe1840_00fe1840 h); extern "C" void fn_010577a4(void* q, int k, const u32* t);
void f_00fe1840(void* q) { Hs_00fe1840_00fe1840 h; h.a = fn_00fe166c; h.b = fn_00fe1910; h.p = g_t; h.n = 8; g_t[0] = fn_00fe3e58; g_t[1] = fn_00fe4888; g_t[2] = fn_00fe3908; g_t[3] = fn_00fe1e20; g_t[4] = fn_00fe1f34; g_t[5] = fn_00fe2840; g_t[6] = fn_00fe29ec; g_t[7] = fn_00fe2568; fn_01057794(q, 3, h); fn_010577a4(q, 3, lbl_0129c460); }
// as ._Z10f_00fe1840Pv 00fe1840
