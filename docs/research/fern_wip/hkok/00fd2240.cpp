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
struct Cm { u32 a; void* m_4; u32 z[2]; u16 y; u16 m_18; struct Cl* gc() const __asm__("fn_010576d4"); }; struct Cl { Cl* pa() const __asm__("fn_010576a4"); const Cm* gm(const char* n) const __asm__("fn_01057694"); int nm() const __asm__("fn_010576b4"); const Cm* mi(int i) const __asm__("fn_010576c4"); }; struct Mp { u64 gd(u64 k, u64 d) __asm__("fn_01057674"); int in(u64 k, u64 v) __asm__("fn_01057684"); }; extern Cl g_0157f204; 
void f(Cl* c, Mp& m) { const u32 v = m.gd((u64)(u32)c, 0); if (v & 1) return; m.in((u64)(u32)c, v | 1); { Cl& k = g_0157f204; const int off = k.gm("hasVtable")->m_18; Cl* p = c; while (p->pa()) { *(int*)((u32)off + (u32)p) = 0; p = p->pa(); } char* w = (char*)p + off; if (*w) { int* n = (int*)((char*)p + k.gm("numImplementedInterfaces")->m_18); ++*n; } *(int*)w = 0; } for (int i = 0; i < c->nm(); i++) { const Cm& e = *c->mi(i); if (e.m_4) f_00fd2240(e.gc(), m); } if (c->pa()) f_00fd2240(c->pa(), m); }
// as ._Z1fP2ClR2Mp 00fd2240