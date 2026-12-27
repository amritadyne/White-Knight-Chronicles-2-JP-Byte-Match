#include "wkc2.h"

extern "C" {
struct chara {
    virtual ~chara();
    virtual void chara_v2();
    virtual void chara_v3();
    virtual void chara_v4();
    virtual void chara_v5();
    virtual void chara_v6();
    virtual void chara_v7();
    virtual void chara_v8();
    virtual void chara_v9();
    virtual void chara_v10();
    virtual void chara_v11();
    virtual void chara_v12();
    virtual void chara_v13();
    virtual void chara_v14();
    virtual void chara_v15();
    virtual void chara_v16();
    virtual void chara_v17();
    virtual void chara_v18();
    virtual void chara_v19();
    virtual void chara_v20();
    virtual void chara_v21();
    virtual void chara_v22();
    virtual void chara_v23();
    virtual void chara_v24();
    virtual void chara_v25();
    virtual void chara_v26();
    virtual bool vf27();
    virtual bool vf28();
};
struct player : chara {
    virtual void p29();
    virtual void p30();
    virtual void p31();
    virtual void p32();
    virtual void* vf33(int);
};
struct item {
    virtual ~item();
    virtual void item_v2();
    virtual void item_v3();
    virtual void* vf4();
    virtual void item_v5();
    virtual void item_v6();
    virtual bool vf7();
};
struct equip : item {
    virtual void e8();
    virtual void e9();
    virtual void e10();
    virtual void e11();
    virtual void e12();
    virtual void e13();
    virtual void e14();
    virtual void e15();
    virtual void e16();
    virtual void e17();
    virtual void* vf18();
    virtual void* vf19();
    virtual void* vf20();
};
chara* fn_003a0ba0(void*, void*);
static item* __attribute__((noinline)) stub_003e45c4(void* p0, void* p1) { item* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }


static int __attribute__((noinline)) stub_003e711c(void* p0, void* p1, void* p2, void* p3, void* p4, int p5) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; }
static int __attribute__((noinline)) stub_003e895c(void* p0, void* p1, int p2, void* p3, int p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
static int __attribute__((noinline)) stub_003e91fc(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

struct unk_003ec034_l;
struct unk_003ec034_gm1208;
struct unk_003ec034_gm1208_0;
struct unk_003ec034_gm1208_0_6c;
struct unk_003ec034_gm1208_0_6c_8;
struct unk_003ec034_l {
    u32 f_0;
};
struct unk_003ec034_gm1208 {
    unk_003ec034_gm1208_0* f_0;
};
struct unk_003ec034_gm1208_0 {
    char pad_0[108];
    unk_003ec034_gm1208_0_6c* f_6c;
};
struct unk_003ec034_gm1208_0_6c {
    char pad_0[8];
    unk_003ec034_gm1208_0_6c_8* f_8;
};
struct unk_003ec034_gm1208_0_6c_8 {
    char pad_0[268];
    u32 f_10c;
};
extern unk_003ec034_gm1208 g_003ec034_0;
static inline void* mgr() { unk_003ec034_gm1208_0_6c* p = g_003ec034_0.f_0->f_6c; if (p) { if (p->f_8) return (void*)p->f_8->f_10c; } return 0; }
int fn_003ec034(void* a0, void* a1, void* a2, int a3) {
    void* m = mgr();
    if (!m) return 0;
    chara* o = fn_003a0ba0(m, a1);
    if (!o) return 0;
    if (!o->vf28()) { if (!o->vf27()) return 0; }
    void* q = dynamic_cast<player*>(o)->vf33(0);
    if (!q) return 0;
    item* i = stub_003e45c4(a0, a2);
    if (!i) return 0;
    if (i->vf7()) {
        u32 l = 0;
        if (!stub_003e895c(q, i->vf4(), a3, &l, 1)) return 0;
        stub_003e895c(q, i->vf4(), a3, &l, 0);
        stub_003e91fc(a0, a2, a3);
        return 1;
    }
    equip* e = dynamic_cast<equip*>(i);
    if (!e) return 0;
    void *w = i->vf4(); void* x = e->vf18(); void* y = e->vf19(); void* z = e->vf20();
    if (!stub_003e711c(q, w, x, y, z, 1)) return 0;
    w = i->vf4(); x = e->vf18(); y = e->vf19(); z = e->vf20();
    stub_003e711c(q, w, x, y, z, 0);
    stub_003e91fc(a0, a2, 1);
    return 1;
}

}
