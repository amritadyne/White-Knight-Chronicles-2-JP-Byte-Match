exec(open('/tmp/claude-0/s/551377546439/scratchpad/p27.py').read().split("\nif __name__")[0])
E={}
ES='struct emitter : any_object { char pad_4[12]; u32 f_10; };\nextern "C" { void fn_00bc7990(sound_bank* h, u32 id); void fn_00bc79a0(sound_bank* h, u32 id, bool on); }\nstatic inline emitter* as_emitter(named_object* o) { return dynamic_cast<emitter*>((any_object*)o); }\nstruct body3 : any_object { char pad_4[68]; u32 f_48; };\nstatic inline body3* act(named_object* o) { return dynamic_cast<body3*>((any_object*)o); }\n'
TL=('if (e == 0 && p == 0) return 1;\n    u32 id;\n    if (e != 0) id = e->f_10;\n    if (p != 0) id = p->f_48;\n    CALL;',
 'u32 id;\n    if (e != 0) { id = e->f_10; if (p != 0) id = p->f_48; }\n    else { if (p == 0) return 1; id = p->f_48; }\n    CALL;',
 'if (e != 0 || p != 0) {\n        u32 id = p != 0 ? p->f_48 : e->f_10;\n        CALL;\n    }',
 'if (e != 0 || p != 0) {\n        u32 id = e != 0 ? e->f_10 : 0;\n        if (p != 0) id = p->f_48;\n        CALL;\n    }',
 'if (e == 0 && p == 0) return 1;\n    CALL2;')
for a,pre,c in (('005016f0','','fn_00bc7990(g_scene->f_14, ID)'),('00501b78','    bool on = n > 1 && fn_0003f9e4(v + 1) != 0;\n','fn_00bc79a0(g_scene->f_14, ID, on)')):
    put(a,*[[ES+'extern "C" int F(script_value* v, int n) {\n    const char* s = fn_0003faac(v);\n'+pre+'''    emitter* e = as_emitter(g_resources->b.get(hash(s)));
    body3* p = act(g_resources->a.get(hash(s)));
    '''+x.replace('CALL2',c.replace('ID','(p != 0 ? p->f_48 : e->f_10)')).replace('CALL',c.replace('ID','id'))+'\n    return 1;\n}'] for x in TL])
put('004f7ebc',*[['struct mover { '+''.join(f'virtual void m{i}(); ' for i in range(15))+'virtual void attach(mover* o, const char* t, int k, int l, int m); };\nstruct unit : any_object { char pad_4[28]; unit* f_20; };\nextern "C" void fn_005199a0(unit* a, unit* b);\n'+'''extern "C" int F(script_value* v) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    const char* s2 = fn_0003faac(a++);
    const char* t = fn_0003faac(a);
    unit* p = dynamic_cast<unit*>((any_object*)g_resources->a.get(hash(s)));
    if (p == 0) return 0;
    unit* q = dynamic_cast<unit*>((any_object*)g_resources->a.get(hash(s2)));
    if (q == 0) return 0;
    mover* mq = (mover*)fn_0051387c(q);
    mover* mp = (mover*)fn_0051387c(p);
    if (mq != 0 && mp != 0) mq->attach(mp, t, 0, 0, 0);
    if (q->f_20 != 0) fn_005195fc(q->f_20, q);
    fn_005199a0(p, q);
    q->f_20 = p;
    return 1;
}''']])

MS="""struct motion;
extern "C" void fn_0001b238(motion* m);
struct motion { float f_0; char pad_4[44]; float f_30, f_34; char pad_38[16]; int f_48; char pad_4c[4]; motion() { fn_0001b238(this); } };
struct __attribute__((aligned(8))) motion_opts { union { u32 u; float f; } f_0; float f_4, f_8; u16 f_c; u16 bit_0 : 1; u16 bit_1 : 1; u16 bit_2 : 1; u16 bit_3 : 13; };
extern "C" void fn_002117e4(void* s, u32 id, int k, motion* m, motion_opts* o);
struct body5 : any_object { char pad_4[68]; u32 f_48; };
struct scene6 { char pad_0[108]; void* f_6c; };

"""
M0='struct motion;\nextern "C" void fn_0001b238(motion* m);\n'
for ff in ('u32 :','u64 :'): pass
BT=[MS,MS.replace('u16 bit_','u32 bit_'),MS.replace('u16 bit_','unsigned long long bit_')]
o1=['o.f_0.u = r; o.f_4 = K1; o.f_8 = b; o.f_c = 1; o.bit_0 = on; o.bit_1 = 0; o.bit_2 = 0;','o.f_8 = b; o.bit_2 = 0; o.f_4 = K1; o.f_c = 1; o.f_0.u = r; o.bit_1 = 0; o.bit_0 = on;']
put('004ff06c',*[[ms+"""extern "C" int F(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    int k = fn_0003f9e4(a++);
    float x = 0.0f, b = 0.0f;
    if (n > 2) x = fn_0003fa18(a++);
    bool on = true;
    if (n > 3) on = fn_0003f9e4(a++) != 0;
    u32 r = 0;
    if (n > 4) { union { float f; u32 u; } c; c.f = fn_0003fa18(a++) / 60.0f; r = c.u; }
    if (n > 5) fn_0003f9e4(a);
    void* sys = ((scene6*)g_scene)->f_6c;
    motion m;
    m.f_0 = x;
    body5* p = (body5*)g_resources->a.get(hash(s));
    motion_opts o;
    """+q.replace('K1','1.0f')+"""
    fn_002117e4(sys, p != 0 ? p->f_48 : 0, k, &m, &o);
    return 1;
}"""] for ms in BT for q in o1])

put('004fb3f8',*[["""struct box { char pad_0[24]; u32 ids[8]; char pad_38[3]; u8 f_3b, f_3c; };
struct __attribute__((aligned(8))) node_ { char pad_0[208]; vecq pos; char pad_e0[1008 - 224]; u32 x0 : 21; u32 moved : 1; u32 x1 : 10; void place(const vecq& p); };
struct body4 : any_object { char pad_4[64]; bool f_44; char pad_45[3]; void* f_48; };
struct flags4 { u32 f_0; """+fb+""" };
extern "C" { box* box_of(void* q, void* id) asm(".fn_002e59c8"); node_* node_of(world* w, void* id) asm(".fn_001684d8"); void fn_001717c4(world* w); void fn_00156da0(void* n, const vecq* p); void fn_0016bd3c(world* w, int k, void* p); }
extern "C" int F(script_value* v) {
    const char* s = fn_0003faac(v);
    if (s != 0) {
    void* q = ((scene3*)g_scene)->f_0;
    world* w = ((scene3*)g_scene)->w;
    body4* p = dynamic_cast<body4*>((any_object*)g_res.set->a.get(hash(s)));
    if (p != 0) {
    void* id = p->f_48;
    if (id != 0) {
    box* b = box_of(q, id);
    if (b != 0 && (b->f_3c == 0 || b->f_3b == 1)) {
    b->f_3b = 2;
    fn_001717c4(w);
    node_* m = node_of(w, id);
    if (m != 0 && ((flags4*)g_res.info)->is_on()) {
        fn_0017bc54(m, 0);
        fn_0017b9c0(m);
        m->moved = 0;
    }
    if (p->f_44) {
        void* g = fn_0016820c(w, (u32)id);
        if (g != 0) fn_0016bd3c(w, 5, g);
        """+lp+"""
    }
    offset_info* o = (offset_info*)g_res.info;
    """+e+"""
    }
    }
    }
    }
    return 1;
}"""] for fb in ('u32 x0 : 6; u32 on : 1; u32 x1 : 25; bool is_on() const { return on; }','u32 x0 : 6; u32 on : 1; u32 x1 : 25; u32 is_on() const { return on; }','u32 bits; bool is_on() const { return (bits >> 25) & 1; }','u32 x0 : 6; bool on : 1; u32 x1 : 25; bool is_on() const { return on; }') for lp in ('for (int i = 0; i < 8; i++) {\n            if (b->ids[i] != 0) {\n                void* h = fn_0016820c(w, b->ids[i]);\n                if (h != 0) fn_0016bd3c(w, 5, h);\n            }\n        }',)
 for e in ('if (o->f_6c && m != 0) {\n        vecq d(o->x, o->y, o->z);\n        d += m->pos;\n        fn_00156da0(m, &d);\n    }','if (o->f_6c && m != 0) {\n        vecq d;\n        d.v = __builtin_altivec_vaddfp(vecq(o->x, o->y, o->z).v, m->pos.v);\n        fn_00156da0(m, &d);\n    }','if (o->f_6c && m != 0) {\n        vecq d(o->x, o->y, o->z);\n        vecq r;\n        r.v = __builtin_altivec_vaddfp(d.v, m->pos.v);\n        fn_00156da0(m, &r);\n    }')])
for a,l in E.items(): D[a]=l; U[a]=[y for b in l for y in dict.fromkeys((typed(dyn(b)),dyn(b)))]
U={a:l for a,l in U.items() if not os.path.exists(S+f'ok/{a}.cpp')}
if __name__=='__main__': wr2(U); print(' '.join(a for a in E if a in U))
