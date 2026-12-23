#include "wkc2.h"
struct hkRefObj { void addReference() __asm__("fn_00c91ca4"); void removeReference() __asm__("fn_00c922e8"); };
struct unk_00cd8f24 { char pad[96]; hkRefObj* m_ref; };
extern "C" void fn_00cd8f24(unk_00cd8f24* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00cee848 { char pad[28]; hkRefObj* m_ref; };
extern "C" void fn_00cee848(unk_00cee848* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00ded838 { char pad[224]; hkRefObj* m_ref; };
extern "C" void fn_00ded838(unk_00ded838* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00ded89c { char pad[228]; hkRefObj* m_ref; };
extern "C" void fn_00ded89c(unk_00ded89c* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00ded900 { char pad[232]; hkRefObj* m_ref; };
extern "C" void fn_00ded900(unk_00ded900* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00dfe678 { char pad[280]; hkRefObj* m_ref; };
extern "C" void fn_00dfe678(unk_00dfe678* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00e067e8 { char pad[80]; hkRefObj* m_ref; };
extern "C" void fn_00e067e8(unk_00e067e8* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00e57224 { char pad[176]; hkRefObj* m_ref; };
extern "C" void fn_00e57224(unk_00e57224* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00e5950c { char pad[24]; hkRefObj* m_ref; };
extern "C" void fn_00e5950c(unk_00e5950c* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
struct unk_00e5abbc { char pad[172]; hkRefObj* m_ref; };
extern "C" void fn_00e5abbc(unk_00e5abbc* self, hkRefObj* p)
{
    if (p) p->addReference();
    if (self->m_ref) self->m_ref->removeReference();
    self->m_ref = p;
}
