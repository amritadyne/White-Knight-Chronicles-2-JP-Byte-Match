// Constructor of a ball and socket constraint's data (C1 and C2).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } float& operator()(int i) { return ((float*)this)[i]; } };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} };
extern "C" void fn_00cb71f4(u8*, const float&);
struct hkUFloat8 { u8 v; hkUFloat8& operator=(const float& f) { fn_00cb71f4(&v, f); return *this; } };

struct Data : hkReferencedObject { u32 userData; Data() : userData(0) {} virtual ~Data(); };
struct Trans { u16 type; hkVector4 a, b; Trans() : type(3) {} }; struct Ball { u16 type; u8 notify; hkUFloat8 stab; float maxImpulse; Ball() : type(5) { notify = 0; stab = 1.0f; maxImpulse = 3.40282002e+38f; } };
struct unk_00e56548 : Data { struct Atoms { Trans t; Ball b; } __attribute__((aligned(16))) atoms; unk_00e56548(); virtual ~unk_00e56548(); };
unk_00e56548::unk_00e56548() { atoms.t.a.setZero4(); atoms.t.b.setZero4(); }
