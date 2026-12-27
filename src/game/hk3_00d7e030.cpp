// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7e030 { char m_bool; hkBool_00d7e030() {} hkBool_00d7e030(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7e030 { int m_finishing; };
struct hkThreadMemory_00d7e030 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7e030* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7e030 {  virtual ~hkBaseObject_00d7e030() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d7e030 : hkBaseObject_00d7e030 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d7e030() { m_referenceCount = 1; } 
    hkReferencedObject_00d7e030(hkFinishLoadedObjectFlag_00d7e030) {}
    virtual ~hkReferencedObject_00d7e030() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7e030* b = static_cast<hkReferencedObject_00d7e030*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7e030* b = static_cast<hkReferencedObject_00d7e030*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7e030> struct hkArray_00d7e030 { T_00d7e030* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7e030() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7e030(hkFinishLoadedObjectFlag_00d7e030) {}
  ~hkArray_00d7e030() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7e030), 24); }
  T_00d7e030& operator[](int i) { return m_data[i]; } const T_00d7e030& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7e030* begin() { return m_data; }
  void pushBack(const T_00d7e030& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7e030)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct In_00d7e030; struct Cd_00d7e030 { u32 z[3]; const Cd_00d7e030* m_12; u32 y[3]; u32 m_28; }; struct Co_00d7e030 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual u32 fi(u32 k) const; }; struct GF_00d7e030 { u32 z[13]; u32 m_52[32]; hkBool_00d7e030 ic(const In_00d7e030& i, const Cd_00d7e030* a, const Cd_00d7e030* b, const Co_00d7e030& ca, const Co_00d7e030& cb, u32 ka, u32 kb) const; hkBool_00d7e030 ii(u32 a, u32 b) const {  if (((a ^ b) & 0xffff0000) == 0 && (a & 0xffff0000) != 0) { const int sa = (a >> 5) & 31, sb = (b >> 5) & 31, da = (a >> 10) & 31, db = (b >> 10) & 31; if (sa == db) return false; if (da == sb) return false; return true; } return (m_52[a & 31] & (1 << (b & 31))) != 0; } }; static inline u32 gi(const Co_00d7e030& c, const Cd_00d7e030* a, u32 k) { u32 r = c.fi(k); if (r == 0xffffffff) { for (; a->m_12; a = a->m_12) {} r = a->m_28; } return r; }
hkBool_00d7e030 GF_00d7e030::ic(const In_00d7e030& i, const Cd_00d7e030* a, const Cd_00d7e030* b, const Co_00d7e030& ca, const Co_00d7e030& cb, u32 ka, u32 kb) const { const u32 x = gi(ca, a, ka); const u32 y = gi(cb, b, kb); return ii(x, y); }
// as ._ZNK11GF_00d7e0302icERK11In_00d7e030PK11Cd_00d7e030S5_RK11Co_00d7e030S8_jj 00d7e030
