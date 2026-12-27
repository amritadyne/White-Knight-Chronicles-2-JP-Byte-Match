// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e4e264 { char m_bool; hkBool_00e4e264() {} hkBool_00e4e264(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e4e264 { int m_finishing; };
struct hkThreadMemory_00e4e264 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e4e264* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e4e264 {  virtual ~hkBaseObject_00e4e264() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e4e264 : hkBaseObject_00e4e264 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e4e264() { m_referenceCount = 1; } 
    hkReferencedObject_00e4e264(hkFinishLoadedObjectFlag_00e4e264) {}
    virtual ~hkReferencedObject_00e4e264() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e4e264* b = static_cast<hkReferencedObject_00e4e264*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e4e264* b = static_cast<hkReferencedObject_00e4e264*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e4e264> struct hkArray_00e4e264 { T_00e4e264* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e4e264() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e4e264(hkFinishLoadedObjectFlag_00e4e264) {}
  ~hkArray_00e4e264() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e4e264), 24); }
  T_00e4e264& operator[](int i) { return m_data[i]; } const T_00e4e264& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e4e264* begin() { return m_data; }
  void pushBack(const T_00e4e264& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e4e264)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct KB_00e4e264 { virtual void a(); ~KB_00e4e264() {  } }; struct KC_00e4e264 : KB_00e4e264 { u32 z[47]; float m_192; u32 y[0]; virtual void a(); KC_00e4e264(); void go(void* t, void* a, void* b, void* c, void* d, void* e, void* f, void* g) __asm__("fn_01056e04"); }; extern const float g_f[] __asm__("lbl_0141e160"); inline KC_00e4e264::KC_00e4e264() { m_192 = g_f[6]; } struct LC_00e4e264 { u32 z[5]; void* m_20; void c(void* a, void* b, void* c, void* d, void* e, void* f, void* g) const; };
void LC_00e4e264::c(void* a, void* b, void* c, void* d, void* e, void* f, void* g) const { KC_00e4e264 k; k.go(m_20, a, b, c, d, e, f, g); }
// as ._ZNK11LC_00e4e2641cEPvS0_S0_S0_S0_S0_S0_ 00e4e264
