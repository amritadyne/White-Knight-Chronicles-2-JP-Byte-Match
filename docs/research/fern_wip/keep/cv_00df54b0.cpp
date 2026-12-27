#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return 0 != m_bool; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
enum Q2 { Q0_, Q1_, Q2_, Q3_ }; struct Is { u32 z[9]; u32 a:18; Q2 f12:2; u32 lo:12; u8 g12() const { return f12; } };  struct Wd; struct En; struct Op { u8 m_0; En* m_4; u32 z[2]; Op(En* e) : m_0(33), m_4(e) {} }; extern "C" void fn_00e420b8(Wd* w, Is* i); struct Wd { u32 z[36]; int m_144; u8 y[657]; u8 m_805[2]; u8 m_807; void q(const Op& o) __asm__("fn_00e05dc8"); }; struct Mo { u32 z[2]; volatile u8 m_8; u8 m_9; u16 m_10[2]; void st(const u8* c, int d) { int b = c[1]; int a = c[0]; if ((d & 3u) < (m_9 & 3u)) a = ~a; if (d < m_9) b = ~b; m_10[0] = (m_10[0] & 0x3fff) | (a << 14); m_10[1] = (m_10[1] & 0x3fff) | (b << 14); } }; struct En { u32 z[2]; Wd* m_8; u32 y[47]; Is* m_200; u32 x[5]; Mo m_224; void dy(); }; void En::dy() { if (m_8 && m_8->m_144) { m_8->q(Op(this)); return; } if (m_200 && m_200->g12()) return; if (m_224.m_8 == 5 || !m_8) return; Mo& m = m_224; m_224.m_10[1] = m_224.m_10[0] = 0; fn_00e420b8(m_8, m_200); m.st(m_8->m_805, m_8->m_807); }
// as ._ZN2En2dyEv 00df54b0