#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct Ph; extern "C" { void* fn_01057264(void*, int, int); void fn_01057274(Ph*); void fn_01057384(Ph*, void*); void fn_01057394(Ph*, void*); } struct PL { virtual ~PL() {} virtual void p0(); }; struct RL : hkReferencedObject, PL { void* m_12; RL() {} virtual void p0(); virtual void r0(); }; struct Bd { u32 z[4]; u32 m_16; }; struct Ar { Ph** d; int n; int c; }; struct WC : hkReferencedObject { u8 m_8; u8 m_9; void* m_12; WC() : m_8(0) {} virtual void w0(); }; struct RC : WC { Ph* m_16; RL m_20; static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(fn_01057264(TM, n, 11)); b->m_memSizeAndFlags = (u16)n; return b; } RC() : m_16(0) { m_12 = 0; m_8 = 0; m_9 = 1; } virtual void w0(); RC* cl(Bd& b, Ar& a); }; RC* RC::cl(Bd& b, Ar& a) { RC* n = new RC; n->m_16 = a.d[0]; fn_01057274(n->m_16); fn_01057384(n->m_16, static_cast<PL*>(&m_20)); fn_01057394(n->m_16, static_cast<PL*>(&n->m_20)); n->m_12 = m_12; n->m_20.m_12 = &b.m_16; return n; }
// as ._ZN2RC2clER2BdR2Ar 00f5b724