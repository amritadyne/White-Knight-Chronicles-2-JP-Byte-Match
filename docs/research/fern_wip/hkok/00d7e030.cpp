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
    virtual ~hkReferencedObject() ;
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
struct In; struct Cd { u32 z[3]; const Cd* m_12; u32 y[3]; u32 m_28; }; struct Co { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual u32 fi(u32 k) const; }; struct GF { u32 z[13]; u32 m_52[32]; hkBool ic(const In& i, const Cd* a, const Cd* b, const Co& ca, const Co& cb, u32 ka, u32 kb) const; hkBool ii(u32 a, u32 b) const {  if (((a ^ b) & 0xffff0000) == 0 && (a & 0xffff0000) != 0) { const int sa = (a >> 5) & 31, sb = (b >> 5) & 31, da = (a >> 10) & 31, db = (b >> 10) & 31; if (sa == db) return false; if (da == sb) return false; return true; } return (m_52[a & 31] & (1 << (b & 31))) != 0; } }; static inline u32 gi(const Co& c, const Cd* a, u32 k) { u32 r = c.fi(k); if (r == 0xffffffff) { for (; a->m_12; a = a->m_12) {} r = a->m_28; } return r; }
hkBool GF::ic(const In& i, const Cd* a, const Cd* b, const Co& ca, const Co& cb, u32 ka, u32 kb) const { const u32 x = gi(ca, a, ka); const u32 y = gi(cb, b, kb); return ii(x, y); }
// as ._ZNK2GF2icERK2InPK2CdS5_RK2CoS8_jj 00d7e030
