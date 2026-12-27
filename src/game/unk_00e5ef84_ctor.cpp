// Constructor of a constraint's data: two rotations and an angular limit (C1 and C2).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } float& operator()(int i) { return ((float*)this)[i]; } };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} };
struct Rot { hkVector4 c0, c1, c2; hkVector4& col(int i) { return (&c0)[i]; } void identity() { col(0).setZero4(); col(1).setZero4(); col(2).setZero4(); col(0)(0) = 1.0f; col(1)(1) = 1.0f; col(2)(2) = 1.0f; } };
struct Data : hkReferencedObject { u32 userData; Data() : userData(0) {} virtual ~Data(); };
struct RotAtom { u16 type; Rot a, b; RotAtom() : type(4) {} }; struct Ang { u16 type; u8 on, axis; float x, y, z; Ang() : type(14) { on = 1; } }; struct Ang2 { u16 type; u8 on; Ang2() : type(12) {} };
struct unk_00e5ef84 : Data { struct Atoms { RotAtom r; Ang l; Ang2 g; } __attribute__((aligned(16))) atoms; unk_00e5ef84(); virtual ~unk_00e5ef84(); };
unk_00e5ef84::unk_00e5ef84() { atoms.r.a.identity(); atoms.r.b.identity(); atoms.g.on = 0; atoms.l.axis = 0; atoms.l.x = -3.14159274f; atoms.l.y = 3.14159274f; atoms.l.z = 1.0f; }
