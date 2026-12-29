#include "wkc2.h"
// The part of Havok's reflection headers these files need.
class hkFinishLoadedObjectFlag { public:  int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkClass {
    u32 m_words[12];
    hkClass(const char* name, const hkClass* parent, int objectSize, const hkClass** interfaces, int numInterfaces,
            const void* enums, int numEnums, const void* members, int numMembers, const void* defaults,
            const void* attributes, u32 flags, u32 version) __asm__("fn_00c92cd0");
};
struct hkTypeInfo {
    const char* m_typeName;
    void (*m_finishLoadedObjectFunction)(void*, int);
    void (*m_cleanupLoadedObjectFunction)(void*);
    const void* m_vtable;
    hkTypeInfo(const char* name, void (*finish)(void*, int), void (*cleanup)(void*), const void* vtable)
        : m_typeName(name), m_finishLoadedObjectFunction(finish), m_cleanupLoadedObjectFunction(cleanup), m_vtable(vtable) {}
};
struct stub_00d957cc_Array { void* m_data; int m_size; int m_capacityAndFlags; stub_00d957cc_Array() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {} };

struct Sh_00d957cc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual ~Sh_00d957cc(); int a[3]; };
struct Co_00d957cc { virtual ~Co_00d957cc(); int a[19]; };
struct Me_00d957cc : Sh_00d957cc, Co_00d957cc { Me_00d957cc(hkFinishLoadedObjectFlag f) __asm__("fn_00d96528"); virtual ~Me_00d957cc(); };
struct Fm_00d957cc : Me_00d957cc { Fm_00d957cc(hkFinishLoadedObjectFlag f) : Me_00d957cc(f) {} virtual ~Fm_00d957cc(); };
void fn_00d95720(void* p, int f); void fn_00d9576c(void* p);
extern const hkClass p_0157ade0;
extern const hkClass hkpFastMeshShapeClass;
const hkClass hkpFastMeshShapeClass("hkpFastMeshShape", &p_0157ade0, 96, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0);
static inline const void* getVtable_00d957cc()
{
    union { void* ptr __attribute__((aligned(16))); char buf[sizeof(Fm_00d957cc)]; } u;
    hkFinishLoadedObjectFlag f; f.m_finishing = 0;
    new (u.buf) Fm_00d957cc(f);
    return u.ptr;
}
extern const hkTypeInfo hkpFastMeshShapeTypeInfo;
const hkTypeInfo hkpFastMeshShapeTypeInfo("hkpFastMeshShape", fn_00d95720, fn_00d9576c, getVtable_00d957cc());
// as ._Z41__static_initialization_and_destruction_0ii 00d957cc
