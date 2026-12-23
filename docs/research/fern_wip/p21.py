exec(open('/tmp/claude-0/s/551377546439/scratchpad/p20.py').read())
E={}
add('004fa794',*['''int F(script_value* v) {
    const char* s = fn_0003faac(v);
    world* w = g_scene->w;
    named_object* o = g_resources->a.get(hash(s));
    if (o != 0) {
        void* p = fn_0016820c(w, o->f_48);
        const char* t = fn_0003faac(v + 1);
        BB
        fn_0016a8b4(w, p, 6, t, &m, 0);
        return 1;
    }
    return 0;
}'''.replace('BB',b) for b in ('message m; m.f_0 = 20; m.f_8 = 0;','message m; m.f_8 = 0; m.f_0 = 20;','message m = { 20 };','message m; __builtin_memset(&m, 0, 12); m.f_0 = 20;')])
E['004fa794']=['struct message { u32 f_0, f_4, f_8; };\nextern "C" '+x for x in E['004fa794']]
add('004fe588',*['''int F(script_value* v, int n) {
    const char* s = fn_0003faac(v++);
    float a = 0.0f, b = 0.0f;
    int k = fn_0003f9e4(v++);
    if (n > 2) a = fn_0003fa18(v++);
    if (n > 3) b = fn_0003fa18(v);
    named_object* o = g_resources->a.get(hash(s));
    if (o != 0) {
        CC
    }
    return 1;
}'''.replace('CC',c) for c in ('if (k != 0) { o->f_94 = a; o->f_98 = b; o->f_90 = 1; } else o->f_90 = 0;','if (k != 0) { o->f_98 = b; o->f_90 = 1; o->f_94 = a; } else o->f_90 = 0;',*['if (k != 0) { '+p+' } else o->f_90 = 0;' for p in ['o->f_98 = b; o->f_90 = 1; o->f_94 = a;', 'o->f_98 = b; o->f_94 = a; o->f_90 = 1;', 'o->f_90 = 1; o->f_98 = b; o->f_94 = a;', 'o->f_90 = 1; o->f_94 = a; o->f_98 = b;', 'o->f_94 = a; o->f_98 = b; o->f_90 = 1;', 'o->f_94 = a; o->f_90 = 1; o->f_98 = b;']],*['if (k != 0) { '+p+' } else { o->f_90 = k; }' for p in ['o->f_98 = b; o->f_90 = 1; o->f_94 = a;', 'o->f_98 = b; o->f_94 = a; o->f_90 = 1;', 'o->f_90 = 1; o->f_98 = b; o->f_94 = a;', 'o->f_90 = 1; o->f_94 = a; o->f_98 = b;', 'o->f_94 = a; o->f_98 = b; o->f_90 = 1;', 'o->f_94 = a; o->f_90 = 1; o->f_98 = b;']],'if (k == 0) { o->f_90 = 0; return 1; } o->f_94 = a; o->f_98 = b; o->f_90 = 1;')])
D.update(E)
for a,l in E.items():
    for i,b in enumerate(l): open(f'build/try/ca/{a}_{i}.cpp','w').write(H+('' if b.startswith(('static','struct','extern')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n')
json.dump(D,open(S+'bodies.json','w'))
