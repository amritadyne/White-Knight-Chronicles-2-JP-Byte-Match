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
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct En { char z[42]; s8 m_42; }; struct FT { char z[8]; u16 m_8; char y[70]; }; struct CF { char z[6832]; s8 m_t[176]; FT m_e[8]; }; struct WO { char z[124]; CF* m_124; };
struct CI; struct EN : En {}; struct SCD : hkReferencedObject { u32 z[10]; SCD(CI* c, EN* a, EN* b) __asm__("fn_00e64d50"); virtual void z0(); }; 
struct CI : hkReferencedObject { u32 m_8; void* m_12; void* m_16; void* m_20; void* m_24; u32 z28[6]; int m_52; CI(int p) __asm__("fn_00dea0f0"); void setPriority(int p) __asm__("fn_00dea300"); virtual void z1(); };
struct CM : hkReferencedObject { int m_8; CM() { m_8 = 0; } virtual void a0(); }; struct DCM : CM { WO* m_w; DCM() {} virtual void a1(); };
struct SC : DCM { u16 m_16, m_18; SCD m_c; CI m_i; SC(WO* w, EN* a, EN* b); virtual void a2(); };
SC::SC(WO* w, EN* a, EN* b) : m_c(&m_i, a, b), m_i(1) { m_i.m_12 = &m_c; m_i.m_20 = a; m_i.m_24 = b; m_w = w; m_i.m_52 = -1; m_18 = 0; m_16 = 0; m_c.m_memSizeAndFlags = 0; m_i.m_memSizeAndFlags = 0; CF* f = w->m_124; int t = f->m_t[a->m_42 * 10 + b->m_42]; m_i.setPriority(f->m_e[t].m_8); }
// as ._ZN2SCC1EP2WOP2ENS3_ 00e530c0
// as ._ZN2SCC2EP2WOP2ENS3_ 00e532a4
