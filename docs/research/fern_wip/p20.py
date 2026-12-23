exec(open('/tmp/claude-0/s/551377546439/scratchpad/p18.py').read())
import json,re
LK='''const char* s = fn_0003faac(v);
    named_object* o = g_resources->X.get(hash(s));
'''
ST='''static inline effect* as_effect(named_object* o) { return o != 0 ? (effect*)fn_00bc3e60(o, &g_type_a, &g_type_b, 0) : 0; }
static inline void* as_actor(named_object* o) { return o != 0 ? fn_00bc3e60(o, &g_type_a, &g_type_c, 0) : 0; }
extern "C" '''
E={}
def add(a,*bs):
    E[a]=[b.replace('LKA',LK.replace('X','a')).replace('LKC',LK.replace('X','c')).replace('LKB',LK.replace('X','b')) for b in bs]
add('00508658','''int F(script_value* v, int n) {
    if (n <= 1) return 0;
    LKA    if (o != 0) fn_004f05ac(v + 1, n, o, 1);
    return 1;
}''')
add('00504fdc',ST+'''int F(script_value* v) {
    LKA    void* p = as_actor(o);
    if (p == 0) return 0;
    return fn_0051387c(p) == 0;
}''',ST+'''int F(script_value* v) {
    LKA    void* p = as_actor(o);
    if (p == 0) return 0;
    return !(fn_0051387c(p) != 0);
}''',ST+'''int F(script_value* v) {
    LKA    void* p = as_actor(o);
    if (p == 0) return 0;
    return (int)fn_0051387c(p) != 0 ? 0 : 1;
}''')
V='''struct part { virtual void m0(); virtual void m1(); virtual void m2(); virtual void m3(); virtual void m4(); virtual void m5(); virtual void m6(); virtual void m7(); virtual void m8(); virtual void m9(); virtual void m10(); virtual void m11(); virtual void m12(); virtual void m13(); virtual void m14(); virtual void m15(); virtual void m16(); virtual void m17(); virtual void show(int on); };
'''
add('004f6ea8',V+ST+'''int F(script_value* v) {
    LKA    void* p = as_actor(o);
    if (p == 0) return 0;
    part* q = (part*)fn_0051387c(p);
    if (q != 0) q->show(1);
    return 1;
}''')
add('00504af8',*['''int F(script_value* v) {
    LKA    u32 id = o != 0 ? o->f_48 : 0;
    world* w = g_scene->w;
    if (w != 0) {
        node* p = (node*)fn_0016820c(w, id);
        T
    }
    return 1;
}'''.replace('T',t) for t in ('if (p->flags & 0x200) fn_001649cc(p, 1024, 0);','if ((p->flags & 0x200) != 0) { fn_001649cc(p, 1024, 0); return 1; }','if (!(p->flags & 0x200)) return 1; fn_001649cc(p, 1024, 0);')])
E['00504af8']=['struct node { char pad_0[32]; u16 flags; };\nextern "C" '+x for x in E['00504af8']]
add('00506ff0',*['''int F(script_value* v, int n) {
    if (n <= 1) return 0;
    LKA    if (o != 0) {
        v++;
        o->fade = fn_0003f9e4(v)Q;
        if (n != 2) o->time = fn_0003fa18(v + 1);
    }
    return 1;
}'''.replace('Q',q) for q in (' != 0','')])
add('00502050',ST+'''int F(script_value* v, int n) {
    if (n != 3) return 0;
    LKC    effect* p = as_effect(o);
    if (p == 0) return 0;
    v++;
    float a = fn_0003fa18(v);
    v++;
    float b = fn_0003fa18(v);
    p->f_19c = a;
    p->f_1a0f = b / g_frame->f_0;
    return 1;
}''',ST+'''int F(script_value* v, int n) {
    if (n != 3) return 0;
    LKC    effect* p = as_effect(o);
    if (p == 0) return 0;
    v++;
    float a = fn_0003fa18(v++);
    float b = fn_0003fa18(v);
    p->f_19c = a;
    p->f_1a0f = b / g_frame->f_0;
    return 1;
}''')
add('004f76c8',ST+'''int F(script_value* v) {
    LKA    void* p = as_actor(o);
    if (p == 0) return 0;
    if (g_res.info->hidden_x) return 1;
    void* q = fn_0051387c(p);
    if (q != 0) { fn_00157368(q, 1); fn_0015730c(q, 1, 30); }
    return 1;
}''')
for a,f in (('00507bf4','f_cc'),('0050794c','f_d0')):
    add(a,*['''int F(script_value* v, int n) {
    if (n <= 0) return 0;
    LKA    if (o != 0) {
        float x = D;
        if (n > 2) x = fn_0003fa18(v + 2);
        o->f = x;
    }
    return 1;
}'''.replace('o->f ',f'o->{f} ').replace('D',d) for d in ('0.0f',)])
add('004faa58',*D['004faa58'])
add('004ffb78',*['''int F(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    const char* t = fn_0003faac(a);
    BT on = 1;
    if (n > 2) on = fn_0003f9e4(a + 1);
    named_object* o = g_resources->b.get(hash(s));
    if (o == 0) return 0;
    handle_id id = o->id;
    if (id.a != 0) fn_00bc62d0(g_scene->f_14, &id, t, CV);
    return 1;
}'''.replace('BT',bt).replace('CV',cv) for bt,cv in (('int','on != 0'),('bool','on'))])
E['004f76c8']=[x.replace('g_resources->','g_res.set->') for x in E['004f76c8']]
E['00504fdc']+=[E['00504fdc'][0].replace('return fn_0051387c(p) == 0;',r) for r in ('bool b = fn_0051387c(p) != 0; return !b;','bool b = fn_0051387c(p) != 0; return b == 0;','return has(p) == 0;','int b = fn_0051387c(p) != 0; return b ^ 1;','return !has(p);','bool b = has(p); return b ? 0 : 1;')]
E['00504fdc']=['static inline bool has(void* p) { return fn_0051387c(p) != 0; }\n'+x for x in E['00504fdc']]
E['004f6ea8']+=[E['004f6ea8'][0].replace('part* q = (part*)fn_0051387c(p);\n    if (q != 0) q->show(1);',r) for r in ('part* r = (part*)fn_0051387c(p);\n    part* q = r;\n    if (r != 0) q->show(1);','void* r = fn_0051387c(p);\n    if (r != 0) ((part*)r)->show(1);','show(fn_0051387c(p));','int r = (int)fn_0051387c(p);\n    if (r != 0) ((part*)r)->show(1);','part* q = part_of(p);\n    if (q != 0) q->show(1);')]
E['004f6ea8']=[x.replace('static inline effect*','static inline void show(void* p) { part* q = (part*)p; if (q != 0) q->show(1); }\nstatic inline part* part_of(void* p) { return (part*)fn_0051387c(p); }\nstatic inline effect*',1) for x in E['004f6ea8']]
E['00502050']+=[E['00502050'][1].replace('p->f_19c = a;\n    p->f_1a0f = b / g_frame->f_0;',r) for r in ('p->set(a, b / g_frame->f_0);','b = b / g_frame->f_0;\n    p->f_19c = a;\n    p->f_1a0f = b;','p->f_1a0f = b / g_frame->f_0;\n    p->f_19c = a;')]
E['00502050']=[x.replace('static inline effect*','struct effect2 : effect { void set(float a, float b) { f_19c = a; f_1a0f = b; } };\nstatic inline effect*',1).replace('p->set(','((effect2*)p)->set(') for x in E['00502050']]
for a,f in (('00507bf4','f_cc'),('0050794c','f_d0')):
    add(a,*['''int F(script_value* v, int n) {
    if (n <= 0) return 0;
    LKA    if (o != 0) {
        float x = 0.0f;
        if (n > 2) { @@ }
        o->f = x;
    }
    return 1;
}'''.replace('o->f ',f'o->{f} ').replace('@@',d) for d in ('v++; float a = fn_0003fa18(v) / g_frame->f_0; v++; x = fn_0003fa18(v) KK/ a;'.replace('KK','' if a=='00507bf4' else '* 30.0f '),)])
E['004ffb78']+=[x.replace('if (id.a != 0) fn_00bc62d0(g_scene->f_14','sound_bank* h = g_scene->f_14;\n    if (id.a != 0) fn_00bc62d0(h') for x in E['004ffb78']]
E['0050255c']=[x.replace('bc3e60(o, &g_type_a, &g_type_b, 0) : 0; }','bc3e60(o, &g_type_a, &g_type_b, 0) : 0; }') for x in D['0050255c'][2:]]
E['004f76c8']+=[x.replace('->hidden_x','->hidden()') for x in E['004f76c8']]
E['004ffb78']=[x.replace('fn_00bc62d0(h, &id, t, on != 0)',r) for x in E['004ffb78'] for r in ('fn_00bc62d0(h, &id, t, on != 0)','fn_00bc62d0b(h, &id, t, on != 0)')]
E['004ffb78']=['extern "C" void fn_00bc62d0b(struct sound_bank* h, void* id, const char* s, bool on) asm(".fn_00bc62d0");\nextern "C" '+x for x in E['004ffb78']]
E['004ffb78']+=[x.replace('handle_id id = o->id;\n    sound_bank* h = g_scene->f_14;',r) for x in E['004ffb78'][-1:] for r in ('scene* g = g_scene;\n    handle_id id = o->id;\n    u32 h = g->f_14;','sound_bank* h = g_scene->f_14;\n    handle_id id = o->id;','return play(g_scene->f_14, o->id, t, on);','return play(*g_scene, o->id, t, on);')]
E['004ffb78']=[x.replace('extern "C" int','static inline int play(sound_bank* h, handle_id id, const char* t, bool on) { if (id.a != 0) fn_00bc62d0b(h, &id, t, on != 0); return 1; }\nstatic inline int play(const scene& s, handle_id id, const char* t, bool on) { sound_bank* h = s.f_14; if (id.a != 0) fn_00bc62d0b(h, &id, t, on != 0); return 1; }\nextern "C" int') for x in E['004ffb78']]
E['004f76c8']+=[x.replace('if (g_res.info->hidden()) return 1;',r) for x in E['004f76c8'][:1] for r in ('if ((g_res.info->bits >> 21) & 1) return 1;','unsigned long b = g_res.info->bits; if ((b >> 21) & 1) return 1;','if (g_res.info->hidden_x == 1) return 1;','bool h = (g_res.info->bits >> 21) & 1; if (h) return 1;','if (((int)(g_res.info->bits >> 21) & 1) != 0) return 1;')]
E['004f6ea8']+=[E['004f6ea8'][0].replace('if (q != 0) q->show(1);\n    return 1;','return shown(q);'),E['004f6ea8'][0].replace('part* q = (part*)fn_0051387c(p);\n    if (q != 0) q->show(1);\n    return 1;','return shown((part*)fn_0051387c(p));'),E['004f6ea8'][0].replace('part* q = (part*)fn_0051387c(p);\n    if (q != 0) q->show(1);\n    return 1;','part* q = (part*)fn_0051387c(p);\n    if (q == 0) return 1;\n    q->show(1);\n    return 1;'),E['004f6ea8'][0].replace('part* q = (part*)fn_0051387c(p);\n    if (q != 0) q->show(1);','part_ref q((part*)fn_0051387c(p));\n    if (q.p != 0) q.p->show(1);'),E['004f6ea8'][0].replace('part* q = (part*)fn_0051387c(p);\n    if (q != 0) q->show(1);','part2* q = (part2*)fn_0051387c(p);\n    if (q != 0) q->show(1);')]
E['004f6ea8']=[x.replace('static inline void show(','struct part_ref { part* p; part_ref(part* a) : p(a) {} };\nstruct part2 : part {};\nstatic inline int shown(part* q) { if (q != 0) q->show(1); return 1; }\nstatic inline void show(',1) for x in E['004f6ea8']]
E['00504fdc']+=[E['00504fdc'][0].replace('return fn_0051387c(p) == 0;',r) for r in ('return (fn_0051387c(p) != 0) ^ 1;','return 1 - has(p);','return has(p) != true;','return !(bool)has(p) ? 1 : 0;','return has(p) ? 0 : 1;','int r = has(p); r ^= 1; return r;','return is_free(p);')]
E['00504fdc']=[x.replace('static inline effect*','static inline bool is_free(void* p) { return !has(p); }\nstatic inline effect*',1) for x in E['00504fdc']]
E['00504fdc']+=[E['00504fdc'][0].replace('return fn_0051387c(p) == 0;',r) for r in ('return !free_of(p);','bool b = free_of(p); return !b;','return free_of(p) ? 0 : 1;','bool b = free_of(p); return b ^ 1;','return free_of(p) == 0;','bool b = free_of(p); return b == false;','return fn_0051387c(p) != 0;')]
E['00504fdc']=[x.replace('static inline effect*','static inline bool free_of(void* p) { return fn_0051387c(p) == 0; }\nstatic inline effect*',1) for x in E['00504fdc']]
E['004f6ea8']+=[E['004f6ea8'][0].replace('if (q != 0) q->show(1);',r) for r in ('show1(q);','show2(q);','show3(q);','part& r = *q; if (q != 0) r.show(1);','part* const r = q; if (q != 0) r->show(1);','if (q != 0) { part* r = q; r->show(1); }','show4(q);')]
E['004f6ea8']=[x.replace('static inline void show(','static inline void show1(part* const& p) { if (p != 0) p->show(1); }\nstatic inline void show2(part* const p) { if (p != 0) p->show(1); }\nstatic inline void do_show(part* p) { p->show(1); }\nstatic inline void show3(part* p) { if (p != 0) do_show(p); }\nstatic inline void do_show4(part& p) { p.show(1); }\nstatic inline void show4(part* p) { if (p != 0) do_show4(*p); }\nstatic inline void show(',1) for x in E['004f6ea8']]
E['004f76c8']+=[x.replace('if (g_res.info->hidden()) return 1;',r) for x in E['004f76c8'][:1] for r in ('if (h_ul(g_res.info)) return 1;','if (h_u8(g_res.info)) return 1;','if (h_int(g_res.info)) return 1;','if (h_int2(g_res.info)) return 1;','if (h_b2(g_res.info)) return 1;','bool h = g_res.info->hidden_x; if (h) return 1;','bool h = g_res.info->hidden_x; if (h == true) return 1;','if (h_l(g_res.info)) return 1;')]
E['004f76c8']=[x.replace('static inline effect*','static inline unsigned long h_ul(info_block* i) { return i->hidden_x; }\nstatic inline long h_l(info_block* i) { return i->hidden_x; }\nstatic inline u8 h_u8(info_block* i) { return i->hidden_x; }\nstatic inline int h_int(info_block* i) { return i->hidden_x; }\nstatic inline int h_int2(info_block* i) { return (i->bits >> 21) & 1; }\nstatic inline bool h_b2(info_block* i) { return (i->bits >> 21) & 1; }\nstatic inline effect*',1) for x in E['004f76c8']]
VV=[]
for m in ('void enable(int on) { show(on); }','void enable(int on) { if (this != 0) show(on); }','int enable(int on) { show(on); return 1; }'):
  for c in ('if (q != 0) q->enable(1);','q->enable(1);','if (q) { q->enable(1); }'):
    VV.append(E['004f6ea8'][0].replace('virtual void show(int on); };','virtual void show(int on); '+m+' };').replace('if (q != 0) q->show(1);',c))
E['004f6ea8']+=VV
D.update(E)
for a,l in E.items():
    for i,b in enumerate(l): open(f'build/try/ca/{a}_{i}.cpp','w').write(H+('' if b.startswith(('static','struct','extern')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n')
json.dump(D,open(S+'bodies.json','w'))
