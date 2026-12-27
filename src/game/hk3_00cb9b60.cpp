// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb9b60 { char m_bool; hkBool_00cb9b60() {} hkBool_00cb9b60(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb9b60 { int m_finishing; };
struct hkThreadMemory_00cb9b60 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb9b60* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb9b60 { hkBaseObject_00cb9b60() { }  hkBaseObject_00cb9b60(int) {} virtual ~hkBaseObject_00cb9b60() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb9b60 : hkBaseObject_00cb9b60 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00cb9b60() { m_referenceCount = 1; } hkReferencedObject_00cb9b60(const hkReferencedObject_00cb9b60&) { m_referenceCount = 1; }
    hkReferencedObject_00cb9b60(hkFinishLoadedObjectFlag_00cb9b60) {}
    virtual ~hkReferencedObject_00cb9b60() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb9b60* b = static_cast<hkReferencedObject_00cb9b60*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb9b60* b = static_cast<hkReferencedObject_00cb9b60*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb9b60> struct hkArray_00cb9b60 { T_00cb9b60* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb9b60() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb9b60(hkFinishLoadedObjectFlag_00cb9b60) {}
  ~hkArray_00cb9b60() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb9b60), 24); }
  T_00cb9b60& operator[](int i) { return m_data[i]; } const T_00cb9b60& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb9b60* begin() { return m_data; }
  void pushBack(const T_00cb9b60& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb9b60)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct ND_00cb9b60 { ND_00cb9b60* nx; }; struct FL_00cb9b60 { ND_00cb9b60* h; int n; ND_00cb9b60* get() { ND_00cb9b60* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00cb9b60* p) { n++; p->nx = h; h = p; } }; struct MM_00cb9b60; extern "C" void fn_00c8e590(MM_00cb9b60*, int, void*, int); extern "C" void* fn_00c8e418(MM_00cb9b60*, int, int); struct MM_00cb9b60 { char z[36]; int lim; FL_00cb9b60 f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL_00cb9b60* q = &f[k]; q->put((ND_00cb9b60*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL_00cb9b60* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM_00cb9b60*)TM)
static inline int row(int n) { if (n <= 16) return 1; if (n <= 32) return 2; if (n <= 48) return 3; if (n <= 64) return 4; if (n <= 96) return 5; if (n <= 128) return 6; if (n <= 160) return 7; if (n <= 192) return 8; if (n <= 256) return 9; if (n <= 320) return 10; if (n <= 512) return 11; if (n <= 544) return 12; if (n <= 1024) return 13; if (n <= 2048) return 14; if (n <= 4096) return 15; if (n <= 8192) return 16; __asm__ volatile("tw 31,1,1"); return -1; }
struct Bk_00cb9b60 { Bk_00cb9b60* nx; }; static inline u32 al(MM_00cb9b60* m, int k) { FL_00cb9b60* q = &m->f[k]; ND_00cb9b60* r = q->h; if (r) { q->n--; q->h = r->nx; } else r = (ND_00cb9b60*)fn_00c8e418(m, k, 29); return (u32)r; }
u32 f_00cb9b60(int n) { MM_00cb9b60* m = MT; return al(m, row(n)); }
// as ._Z10f_00cb9b60i 00cb9b60
