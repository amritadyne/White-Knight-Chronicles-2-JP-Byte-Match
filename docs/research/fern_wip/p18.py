S='/tmp/claude-0/s/551377546439/scratchpad/'
H=open(S+'cc_head.txt').read()
D={
'004f407c':['''int F(script_value* v, int n) {
    if (n <= 0) return 0;
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->a.get(hash(s));
    if (o != 0) fn_00514938(o, B);
    return 1;
}'''.replace('B',b) for b in ('o->on','(int)o->on')],
'0050655c':['''int F(script_value* v) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->a.get(hash(s));
    u32 id = o != 0 ? o->f_48 : 0;
    world* w = g_scene->w;
    if (w != 0) {
        void* p = fn_001684d8(w, id);
        if (p != 0) fn_0017b9c0(p);
    }
    return 1;
}'''],
'00504d84':['''int F(script_value* v) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->a.get(hash(s));
    u32 id = o != 0 ? o->f_48 : 0;
    world* w = g_scene->w;
    if (w != 0) fn_0016b188(w, fn_0016820c(w, id));
    return 1;
}'''],
'005083fc':['''int F(script_value* v, int n) {
    if (n <= 1) return 0;
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->a.get(hash(s));
    if (o != 0) fn_004f05ac(v + 1, n, o, 2);
    return 1;
}'''],
'0050255c':['''int F(script_value* v) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->c.get(hash(s));
    if (o != 0) {
        void* p = fn_00bc3e60(o, &g_type_a, &g_type_b, 0);
        if (p != 0) { fn_0051affc(p); return 1; }
    }
    return 0;
}'''],
'00501488':['''int F(script_value* v) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->b.get(hash(s));
    if (o != 0) {
        fn_00bc7930(g_scene->f_14, o->f_40, 0);
        o->f_40 = 0; o->f_48 = 0; o->f_44 = 0;
        return 1;
    }
    return 0;
}'''],
'005022e8':['''int F(script_value* v, int n) {
    if (n == 2) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->c.get(hash(s));
    if (o != 0) {
        effect* p = (effect*)fn_00bc3e60(o, &g_type_a, &g_type_b, 0);
        if (p != 0) { float f = fn_0003fa18(v + 1); p->f_198 = f; p->f_19c = f; p->f_1a0 = 0; return 1; }
    }
    }
    return 0;
}'''],
'004faa58':['''int F(script_value* v) {
    const char* s = fn_0003faac(v);
    world* w = g_scene->w;
    named_object* o = g_resources->a.get(hash(s));
    if (o != 0) {
        fn_00166f50(w, fn_0016820c(w, o->f_48));
        return 1;
    }
    return 0;
}'''],
}
D['0050255c'].append('''int F(script_value* v) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->c.get(hash(s));
    if (o == 0) return 0;
    void* p = fn_00bc3e60(o, &g_type_a, &g_type_b, 0);
    if (p == 0) return 0;
    fn_0051affc(p);
    return 1;
}''')
D['0050255c'].append('''static inline effect* as_effect(named_object* o) { return o != 0 ? (effect*)fn_00bc3e60(o, &g_type_a, &g_type_b, 0) : 0; }
extern "C" int F(script_value* v) {
    const char* s = fn_0003faac(v);
    effect* p = as_effect(g_resources->c.get(hash(s)));
    if (p == 0) return 0;
    fn_0051affc(p);
    return 1;
}''')
D['0050255c'].append(D['0050255c'][2].replace("if (p == 0) return 0;\n    fn_0051affc(p);\n    return 1;","if (p != 0) { fn_0051affc(p); return 1; }\n    return 0;"))
D['005022e8'].append('''static inline effect* as_effect(named_object* o) { return o != 0 ? (effect*)fn_00bc3e60(o, &g_type_a, &g_type_b, 0) : 0; }
extern "C" int F(script_value* v, int n) {
    if (n != 2) return 0;
    const char* s = fn_0003faac(v);
    effect* p = as_effect(g_resources->c.get(hash(s)));
    if (p == 0) return 0;
    p->f_198 = p->f_19c = fn_0003fa18(v + 1); p->f_1a0 = 0;
    return 1;
}''')
D['005022e8'].append(D['005022e8'][1].replace('p->f_198 = p->f_19c = ','p->f_19c = p->f_198 = '))
D['005022e8'].append(D['005022e8'][1].replace('p->f_198 = p->f_19c = fn_0003fa18(v + 1);','float f = fn_0003fa18(v + 1); p->f_198 = f; p->f_19c = f;'))
D['005067b4']=[x.replace('17b9c0','17b90c') for x in D['0050655c']]
for a,l in D.items():
    for i,b in enumerate(l): open(f'build/try/ca/{a}_{i}.cpp','w').write(H+'extern "C" '+b.replace(' F(',f' fn_{a}(')+'\n')
import json;json.dump(D,open(S+'bodies.json','w'))
