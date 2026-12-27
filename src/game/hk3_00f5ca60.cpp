// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f5ca60 { char m_bool; hkBool_00f5ca60() {} hkBool_00f5ca60(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f5ca60 { int m_finishing; };
struct hkThreadMemory_00f5ca60 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f5ca60* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f5ca60 {  virtual ~hkBaseObject_00f5ca60() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f5ca60 : hkBaseObject_00f5ca60 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f5ca60() { m_referenceCount = 1; } 
    hkReferencedObject_00f5ca60(hkFinishLoadedObjectFlag_00f5ca60) {}
    virtual ~hkReferencedObject_00f5ca60() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f5ca60* b = static_cast<hkReferencedObject_00f5ca60*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f5ca60* b = static_cast<hkReferencedObject_00f5ca60*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f5ca60> struct hkArray_00f5ca60 { T_00f5ca60* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f5ca60() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f5ca60(hkFinishLoadedObjectFlag_00f5ca60) {}
  ~hkArray_00f5ca60() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f5ca60), 24); }
  T_00f5ca60& operator[](int i) { return m_data[i]; } const T_00f5ca60& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f5ca60* begin() { return m_data; }
  void pushBack(const T_00f5ca60& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f5ca60)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern const int al_[] __asm__("lbl_01227558"); extern const int st_[] __asm__("lbl_01227570"); typedef void (*Fn)(const char* s); extern const Fn vt_[] __asm__("lbl_01377f5c"); static inline void al(const char*& p, int a) { const u32 m = a - 1; p = (const char*)(((u32)p + m) & ~m); } static inline void ag(const char*& p, int k) { u32 v = (u32)p; v = (v + al_[k] - 1) & -al_[k]; p = (const char*)v; } 
void f_00f5ca60(int t, int n, int k, const char*& p) { if (!t) return; const int a = al_[k]; *(u32*)&p = (*(u32*)&p + a - 1) & -a; if (t & 0xf0) { if (n < 0) return; const Fn h = vt_[k]; for (int i = 0; i <= n; i++) { h(p); p += st_[k]; } } else { vt_[k](p); p += st_[k]; } }
// as ._Z10f_00f5ca60iiiRPKc 00f5ca60
