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
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
enum AT { A0 = 0, A22 = 22, AMAX = 0x7fff, AN = -1 }; struct Md { u16 m_id; u16 p[7]; u16 m_size; u16 q; Md* m_next; void del() { TM->deallocateChunk(this, m_size, 44); } int gt() const { return (int)m_id; }}; static inline bool im(int t) { return t > 22; } static inline bool im2(int t) { return t > A22; } struct SA { void** d; u16 n; s16 c; ~SA() { if ((s16)c >= 0) TM->deallocateChunk(d, (c & 0x3fff) * sizeof(void*), 24); } };
struct CI : hkReferencedObject { u32 m_8; hkReferencedObject* m_12; Md* m_16; hkReferencedObject* m_20; hkReferencedObject* m_24; int m_28; SA m_32; virtual ~CI(); virtual void c0(); void f() __asm__("fn_00df0110"); };
struct At { u16 m_id; int gt() const { return (int)m_id; } bool is() const { return gt() > 22; } }; static inline void da3(At* a) { while (a->gt() > 22) { Md* n = (Md*)a; a = (At*)n->m_next; n->del(); } } static inline void da4(At* a) { while (a->gt() > 22) { Md* n = (Md*)a; At* x = (At*)n->m_next; n->del(); a = x; } }
static inline void da(Md* m) { while (m->gt() > 22) { Md* n = m->m_next; TM->deallocateChunk(m, m->m_size, 44); m = n; } }
static inline void da2(Md* m) { while (m->gt() > 22) { Md* n = m; m = m->m_next; TM->deallocateChunk(n, n->m_size, 44); } }
CI::~CI() { f(); if (m_20) m_20->removeReference(); if (m_24) m_24->removeReference(); if (m_16) da4((At*)m_16); if (m_12) m_12->removeReference(); }
// as ._ZN2CID1Ev 00dea398
// as ._ZN2CID2Ev 00dea688
