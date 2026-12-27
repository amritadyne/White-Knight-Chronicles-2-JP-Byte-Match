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
struct RO : hkReferencedObject { void ar() const __asm__("fn_00c91ca4"); void rr() const __asm__("fn_00c922e8"); }; struct En : RO {}; struct Da : RO {}; extern "C" { void fn_00c924ac(); void fn_00c918a4() __asm__("._Z10f_00c918a4v"); Da* fn_00df0a98(Da*); } struct Sm { void* d; u16 n; u16 c; Sm() : d(0), n(0), c(0x8000) {} }; struct CI : hkReferencedObject {  static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 44)); b->m_memSizeAndFlags = (u16)n; return b; }  void* m_8; Da* m_12; u32 m_16; En* m_20; En* m_24; u8 m_28, m_29, m_30; Sm m_32; void* m_40; u32 m_44, m_48; int m_52; CI(En* a, En* b, Da* d, u8 p); virtual void c0(); CI* cl(En* a, En* b, int k) const; }; inline CI::CI(En* a, En* b, Da* d, u8 p) : m_8(0), m_12(d), m_28(p), m_29(1), m_30(0), m_52(-16) { m_20 = a; m_24 = b; m_40 = 0; m_44 = 0; m_48 = 0; m_16 = 0; fn_00c924ac(); m_20->ar(); if (m_24) m_24->ar(); m_12->ar(); fn_00c918a4(); } CI* CI::cl(En* a, En* b, int k) const { if (k == 0) { Da* d0 = m_12; const u8 p = m_28; return new CI(a, b, d0, p); } Da* d = fn_00df0a98(m_12); if (d == 0) { d = m_12; d->ar(); } const u8 p = m_28; CI* c = new CI(a, b, d, p); d->rr(); return c; }
// as ._ZNK2CI2clEP2EnS1_i 00dea7b8