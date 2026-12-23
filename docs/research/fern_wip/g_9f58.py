exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
def gen(R):
    ty='float'
    t=H+'''
struct pair_ { u32 a, b; void clear() { PAIR } };
struct channel { TY f_0; TY f_4; u32 f_8, f_c, f_10; pair_ p[4]; u32 f_34, f_38, f_3c, f_40; float f_44; u32 f_48; TY f_4c;
  void clear() { ORDER } void reset() { *this = channel(); } };
struct animator { char pad_0[132]; channel c[5]; };
struct kind_ { u32 f_0; u32 f_4; };
struct model { '''+''.join(f'virtual void m{i}(); ' for i in range(18))+'''virtual void attach(model* o); char pad_4[52]; animator* f_38; kind_* f_3c; };
extern "C" { struct model* model_of(void* p) asm(".fn_0051387c"); void fn_00170b50(world* w, u32 id); }
struct body3 : any_object { char pad_4[64]; bool f_44; char pad_45[3]; u32 f_48; };
extern "C" int fn_004f9f58(script_value* v) {
    const char* s = fn_0003faac(v);
    if (s != 0) {
    world* w = g_scene->w;
    body3* p = (body3*)g_resources->a.get(hash(s));
    if (p != 0) {
    u32 id = p->f_48;
    if (id != 0) {
    model* m = model_of(p);
    if (m != 0) {
        animator* a = m->f_38;
        if (a != 0) { CLEARS }
        ATT
    }
    LOOP
    fn_00170b50(w, id);
    }
    }
    }
    return 1;
}
'''
    t=t.replace('TY',ty).replace('PAIR',R(['a = 0; b = 0;','b = 0; a = 0;','a = b = 0;','*this = pair_(); ']))
    t=t.replace('struct pair_ { u32 a, b;','struct pair_ { '+R(['u32 a, b;','u32 a, b; pair_() : a(0), b(0) {}','u32 a, b; pair_() { a = 0; b = 0; }']))
    n=R([0,1,2,3,4,5,6,7])
    C=['    if (s != 0) {\n','    if (p != 0) {\n','    if (id != 0) {\n']
    for i,c in enumerate(C):
        if n>>i&1:
            j=t.rindex(c); t=t[:j]+c.replace('!= 0) {','== 0) return 1;')+t[j+len(c):]; j=t.rindex('    }\n    return 1;'); t=t[:j]+t[j+6:]
    t=t.replace('ORDER',R(['f_0 = 0; f_4 = 0; f_8 = 0; f_c = 0; f_10 = 0;','f_8 = 0; f_0 = 0; f_4 = 0; f_c = 0; f_10 = 0;','f_8 = 0; f_c = 0; f_10 = 0; f_0 = 0; f_4 = 0;','f_0 = 0; f_8 = 0; f_c = 0; f_10 = 0; f_4 = 0;','f_0 = f_4 = 0; f_8 = f_c = f_10 = 0;'])+R([' p[0].clear(); p[1].clear(); p[2].clear(); p[3].clear();',' for (int i = 0; i < 4; i++) p[i].clear();'])+R([' f_48 = 0; f_4c = 0; f_34 = 0; f_38 = 0; f_3c = 0; f_40 = 0; f_44 = 1.0f;',' f_34 = 0; f_38 = 0; f_3c = 0; f_40 = 0; f_44 = 1.0f; f_48 = 0; f_4c = 0;',' f_4c = 0; f_48 = 0; f_34 = 0; f_38 = 0; f_3c = 0; f_40 = 0; f_44 = 1.0f;',' f_48 = 0; f_4c = 0; f_44 = 1.0f; f_34 = 0; f_38 = 0; f_3c = 0; f_40 = 0;']))
    t=t.replace('CLEARS',R(['a->c[4].clear(); a->c[0].clear();','a->c[0].clear(); a->c[4].clear();']))
    t=t.replace('ATT',R(['if (p->f_44) { if (m->f_3c != 0 && (m->f_3c->f_4 & 0xf0000000) == 0x10000000) m->attach(0); } else m->attach(0);','if (!p->f_44 || (m->f_3c != 0 && (m->f_3c->f_4 & 0xf0000000) == 0x10000000)) m->attach(0);','if (!p->f_44) m->attach(0); else if (m->f_3c != 0 && (m->f_3c->f_4 & 0xf0000000) == 0x10000000) m->attach(0);','if (p->f_44) { kind_* k = m->f_3c; if (k != 0 && (k->f_4 & 0xf0000000) == 0x10000000) m->attach(0); } else m->attach(0);']))
    B=R(['if (e->value != 0) { model* x = model_of(e->value); if (x != 0 && x != m && (model*)x->f_3c == m) x->attach(0); }','named_object* o = e->value; if (o != 0) { model* x = model_of(o); if (x != 0 && m != x && (model*)x->f_3c == m) x->attach(0); }','if (e->value != 0) { model* x = model_of(e->value); if (x != 0 && m != x) if ((model*)x->f_3c == m) x->attach(0); }'])
    t=t.replace('LOOP',R(['for (cache_entry* e = g_resources->a.first(); e != 0; e = g_resources->a.entry(e->next)) { B }','cache_entry* e = g_resources->a.first(); while (e != 0) { B e = g_resources->a.entry(e->next); }','for (cache_entry* e = g_res.set->a.first(); e != 0; e = g_res.set->a.entry(e->next)) { B }']).replace('B ',B+' '))
    return pad(R,t)
