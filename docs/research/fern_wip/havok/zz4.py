from zz3 import *
go('00d957cc','''
struct hkpFastMeshShape_b { u32 v0; char x[12]; u32 v16; char y[76]; };
struct hkpFm_ : stub_00d957cc_Fake { };
''' if 0 else '''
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
''')
go('00dfea98','''
struct Mo_00dfea98 { Mo_00dfea98() {} virtual ~Mo_00dfea98(); char x[284]; };
struct Kf_00dfea98 : Mo_00dfea98 { Kf_00dfea98(hkFinishLoadedObjectFlag f) {} virtual ~Kf_00dfea98(); };
struct Mk_00dfea98 : Mo_00dfea98 { Mk_00dfea98(hkFinishLoadedObjectFlag f) {} virtual ~Mk_00dfea98(); };
void fn_00dfec18(void* p, int f); void fn_00dfe9d0(void* p); void fn_2(void* p, int f); void fn_3(void* p);
extern const hkClass p_0157cd8c;
extern const hkClass hkpKeyframedRigidMotionClass, hkpMaxSizeMotionClass;
const hkClass hkpKeyframedRigidMotionClass("hkpKeyframedRigidMotion", &p_0157cd8c, 288, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0);
template <class T> static inline const void* getV()
{
    union { void* ptr __attribute__((aligned(16))); char buf[sizeof(T)]; } u;
    hkFinishLoadedObjectFlag f; f.m_finishing = 0;
    new (u.buf) T(f);
    return u.ptr;
}
extern const hkTypeInfo hkpKeyframedRigidMotionTypeInfo, hkpMaxSizeMotionTypeInfo;
const hkTypeInfo hkpKeyframedRigidMotionTypeInfo("hkpKeyframedRigidMotion", fn_00dfec18, fn_00dfe9d0, getV<Kf_00dfea98>());
const hkClass hkpMaxSizeMotionClass("hkpMaxSizeMotion", &hkpKeyframedRigidMotionClass, 288, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0);
const hkTypeInfo hkpMaxSizeMotionTypeInfo("hkpMaxSizeMotion", fn_2, fn_3, getV<Mk_00dfea98>());
''')
