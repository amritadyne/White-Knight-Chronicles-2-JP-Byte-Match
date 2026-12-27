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
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pt { u8 z[476]; float m_476; u8 y[12]; float m_492; }; struct Il { u32 z[9]; u32 f0 : 8; u32 f1 : 2; u32 f2 : 2; u32 f3 : 6; u32 f4 : 2; u32 f5 : 12; u32 y[8]; hkArray<Pt*> m_72; }; struct Wo { u32 z[44]; Il* m_176; void ck() __asm__("fn_00e4217c"); }; extern "C" void fn_00e457e8(Wo* w, Il* i); struct EN { u32 z[2]; Wo* m_8; u32 y[47]; Il* m_200; void up(); };
void EN::up() { __typeof__(m_200) b522 = m_200; __typeof__(m_200) b801 = m_200; __typeof__(m_200) b112 = m_200; if (m_200 && m_200->f4) { if (b522->f2 || m_200->f1) { Il* const s = m_8->m_176; m_8->m_176 = 0; m_200->f2 = 0; m_200->f1 = 1; fn_00e457e8(m_8, b801); m_8->m_176 = s; } for (int i = 0; i < b112->m_72.getSize(); i++) { Pt* p = m_200->m_72[i]; p->m_492 = 3.40282e+38f; u32 q170 = p->m_476; q170 = 3.40282e+38f; } m_8->ck(); } }
// as ._ZN2EN2upEv 00df2c50