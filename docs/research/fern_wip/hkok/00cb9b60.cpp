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
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
struct ND { ND* nx; }; struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM; extern "C" void fn_00c8e590(MM*, int, void*, int); extern "C" void* fn_00c8e418(MM*, int, int); struct MM { char z[36]; int lim; FL f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put((ND*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };
#define MT ((MM*)TM)
static inline int row(int n) { if (n <= 16) return 1; if (n <= 32) return 2; if (n <= 48) return 3; if (n <= 64) return 4; if (n <= 96) return 5; if (n <= 128) return 6; if (n <= 160) return 7; if (n <= 192) return 8; if (n <= 256) return 9; if (n <= 320) return 10; if (n <= 512) return 11; if (n <= 544) return 12; if (n <= 1024) return 13; if (n <= 2048) return 14; if (n <= 4096) return 15; if (n <= 8192) return 16; __asm__ volatile("tw 31,1,1"); return -1; }
struct Bk { Bk* nx; }; static inline u32 al(MM* m, int k) { FL* q = &m->f[k]; ND* r = q->h; if (r) { q->n--; q->h = r->nx; } else r = (ND*)fn_00c8e418(m, k, 29); return (u32)r; }
u32 f(int n) { MM* m = MT; return al(m, row(n)); }
// as ._Z1fi 00cb9b60
