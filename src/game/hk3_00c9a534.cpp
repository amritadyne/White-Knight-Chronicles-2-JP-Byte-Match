// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c9a534 { char m_bool; hkBool_00c9a534() {} hkBool_00c9a534(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c9a534 { int m_finishing; };
struct hkThreadMemory_00c9a534 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c9a534* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c9a534 {  virtual ~hkBaseObject_00c9a534() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c9a534 : hkBaseObject_00c9a534 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c9a534() { m_referenceCount = 1; } 
    hkReferencedObject_00c9a534(hkFinishLoadedObjectFlag_00c9a534) {}
    virtual ~hkReferencedObject_00c9a534() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c9a534* b = static_cast<hkReferencedObject_00c9a534*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c9a534* b = static_cast<hkReferencedObject_00c9a534*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c9a534> struct hkArray_00c9a534 { T_00c9a534* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c9a534() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c9a534(hkFinishLoadedObjectFlag_00c9a534) {}
  ~hkArray_00c9a534() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c9a534), 24); }
  T_00c9a534& operator[](int i) { return m_data[i]; } const T_00c9a534& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c9a534* begin() { return m_data; }
  void pushBack(const T_00c9a534& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c9a534)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct ST_00c9a534 { ST_00c9a534() __asm__("._ZN15unk_00cc2ca8_a0C2Ev"); ~ST_00c9a534() __asm__("._ZN15unk_00cc2ddc_a0D2Ev"); int gs(u32* t, int m) __asm__("fn_00cc2cc4"); void du(u32* t, int n, void (*f)(const char*, void*), void* a) __asm__("fn_00cc2cf8"); u32 z[2]; }; extern "C" int fn_00c87090(char* b, int n, const char* f, ...); struct DE_00c9a534 { u32 z[8]; void (*m_32)(const char*, void*); void* m_36; void sh(const char* w, int id, const char* d, const char* f, int l, char s); };
void DE_00c9a534::sh(const char* w, int id, const char* d, const char* f, int l, char s) { char b[2048]; fn_00c87090(b, 2048, "%s(%d): [0x%08X] %s : %s\n", f, l, id, w, d); b[2047] = 0; m_32(b, m_36); if (s) { ST_00c9a534 t; u32 tr[20]; int n = t.gs(tr, 20); if (n > 2) { m_32("Stack trace is:\n", m_36); t.du(tr + 2, n - 2, m_32, m_36); } } }
// as ._ZN11DE_00c9a5342shEPKciS1_S1_ic 00c9a534
