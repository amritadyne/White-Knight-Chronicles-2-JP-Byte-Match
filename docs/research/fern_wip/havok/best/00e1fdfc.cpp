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
struct Bo { int m_v; Bo() {} virtual void a(); }; struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} }; struct MT { u32 t; u16 s; MT() : t((u32)-47), s(0) {} }; struct Bh { u32 id; s8 t, o; u16 g; }; struct Cl { u32 a[4]; s8 o; u8 b[3]; Bh h; u32 x; }; struct Mp { u32 m_0; u32 y[3]; u32 m_16; u32 z[3]; u16 m_32, m_34; u32 m_36, m_40, m_44; Mp() {} Mp(hkFinishLoadedObjectFlag f) { if (f.m_finishing) { m_0 = 1; m_16 = 0; m_32 = 0; m_34 = 0; m_36 = 0; m_40 = 0; } } }; struct WO { virtual void o0(); WO(hkFinishLoadedObjectFlag f); u32 r; u32 m_8, m_12; Cl m_16; Mp m_48; Ar m_96; MT m_108; }; WO::WO(hkFinishLoadedObjectFlag f) : m_48(f) { if (f.m_finishing) { m_16.h.o = (s8)((u32)&m_16 - (u32)&m_16.h); m_16.o = (s8)((u32)&m_16 - (u32)this); } }
// as ._ZN2WOC1E24hkFinishLoadedObjectFlag 00e1fdfc