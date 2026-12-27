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
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct At { u16 t; u16 m_size; u16 m_n; }; struct CD : hkReferencedObject { u32 m_8;  virtual void d0(); }; void* gp(void*);
struct SCD : CD { hkArray<u8> m_12; u32 y[4]; At* m_at; u32 y2; virtual ~SCD() { if (m_at) { TM->deallocateChunk(m_at, m_at->m_size, 4); } }  virtual void z0(); };
struct CI : hkReferencedObject { u32 m_8; void* m_12; void* m_16; void* m_20; void* m_24; u32 z28[7]; virtual ~CI() __asm__("fn_00dea688"); virtual void z1(); };
struct CM : hkReferencedObject { int m_8; virtual void a0(); }; struct DCM : CM { void* m_w; virtual void a1(); };
extern "C" void fn_00e3f708(void* w, CI* c, int k);
struct SC : DCM { u16 m_16, m_18; SCD m_c; CI m_i; virtual ~SC(); virtual void a2(); };
SC::~SC() { if (m_c.m_at->m_n != 0) fn_00e3f708(m_w, &m_i, 1); m_i.m_20 = 0; m_i.m_24 = 0; m_i.m_12 = 0; }
// as ._ZN2SCD1Ev 00e548a0
// as ._ZN2SCD2Ev 00e54b24
