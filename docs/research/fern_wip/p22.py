exec(open('/tmp/claude-0/s/551377546439/scratchpad/p21.py').read())
E={}
XT='''void* fn_0017bcac(void* p, int on, float x, float y, float z);
void* fn_0017bc54(void* p, int on);
void fn_00166670(world* w, void* p, void* m, int a, int b);
void* fn_0020d2bc(void* p, const char* s);
void fn_0020b544(void* p, void* m, float t, u8 flags, int k);
void fn_005128b4(void* p);
void fn_00512c08(void* p, const char* s, void* id);
void fn_004e0700(void* p, bool a, bool b);
void fn_001ff440(void* m);
void fn_0020abf0(void* p, void* m);
void fn_00bc7830(u32 h, void* p);
'''
def add2(a,*bs):
    add(a,*['extern "C" {\n'+XT+'}\n'+(b if b.startswith(('static','struct')) else 'extern "C" '+b) for b in bs])
add2('00506a0c',*['''int F(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    bool on = fn_0003f9e4(a) != 0;
    float x = 0.0f, y = 0.0f, z = 0.0f;
    if (n > 2 && on) {
        a++;
        x = fn_0003fa18(a++);
        y = fn_0003fa18(a++);
        z = fn_0003fa18(a);
    }
    named_object* o = g_resources->a.get(hash(s));
    u32 id = o != 0 ? o->f_48 : 0;
    world* w = g_scene->w;
    if (w != 0) {
        void* p = fn_001684d8(w, id);
        if (p != 0) { CC }
    }
    return 1;
}'''.replace('CC',c) for c in ('if (on) fn_0017bcac(p, 1, x, y, z); else fn_0017bc54(p, 0);','if (!on) fn_0017bc54(p, 0); else fn_0017bcac(p, 1, x, y, z);')])
for z in ('message m; __builtin_memset(&m, 0, 8); m.kind = 12; m.name = hash(t);','message m = { 12 }; m.name = hash(t);','message m; m.kind = 0; m.f_2 = 0; m.name = 0; m.kind = 12; m.name = hash(t);','message m; m.all[0] = 0; m.name = 0; m.kind = 12; m.name = hash(t);'):
  for y in ('if (z != 0 && *z != 0) return 1;','if (z != 0) { if (*z != 0) return 1; }'):
    E.setdefault('004f9c0c',[]).append('extern "C" {\n'+XT+'}\n'+'''struct message { union { struct { u16 kind; u16 f_2; }; u32 all[1]; }; u32 name; };
extern "C" int F(script_value* v) {
    script_value* a = v + 1;
    fn_0003faac(v);
    const char* s = fn_0003faac(a++);
    const char* t = fn_0003faac(a++);
    const char* z = fn_0003faac(a);
    if (t != 0) {
        named_object* o = g_resources->a.get(hash(s));
        if (o != 0) {
            world* w = g_scene->w;
            YY
            ZZ
            fn_00166670(w, fn_0016820c(w, o->f_48), &m, 1, 0);
            return 1;
        }
    }
    return 0;
}'''.replace('YY',y).replace('ZZ',z))
E['004f9c0c']+=[x.replace('if (t != 0) {','if (t == 0) return 0;\n    {') for x in E['004f9c0c'][:4]]+[x.replace('if (t != 0) {','if (t == 0) return 0;\n    {').replace('if (o != 0) {','if (o == 0) return 0;\n        {') for x in E['004f9c0c'][:4]]+[x.replace('if (t != 0) {\n        named_object* o = g_resources->a.get(hash(s));\n        if (o != 0) {','named_object* o;\n    {\n        if (t != 0 && (o = g_resources->a.get(hash(s))) != 0) {') for x in E['004f9c0c'][:4]]
E['004f9c0c']+=[x.replace('return 1;\n        }\n    }\n    return 0;','r = 1;\n        }\n    }\n    return r;') for x in []]
BODY='''int F(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    const char* t = fn_0003faac(a);
    int k = 0; float f = 0.0f; bool b = false;
    if (n > 2) {
        k = fn_0003f9e4(++a);
        if (n > 3) {
            f = fn_0003fa18(++a);
            if (n > 4) b = fn_0003f9e4(a + 1) != 0;
        }
    }
    LKA2    void* p = as_actor(o);
    if (p == 0) return 0;
    model* q = (model*)fn_0051387c(p);
    if (q != 0) {
        TT
    }
    return 1;
}'''.replace('LKA2','named_object* o = g_resources->a.get(hash(s));\n')
MOD='''struct model { char pad_0[56]; void* f_38; };
'''
def st(b): return MOD+ST+b
TT8='''u8 flags = !b;
        if (f <= 0.0f) flags |= 2;
        if (q->f_38 != 0) fn_0020b544(q->f_38, fn_0020d2bc(q->f_38, t), f, flags, k);
        u32 h = g_scene->f_14;
        if (h != 0) fn_00bc7830(h, q);'''
add2('004f8c78')
for init in ('float f = 0.0f; bool b = false; int k = 0;',):
  for tail in ('A','B','C','D','E2','F2','G','H2'):
    for mt in ('void* m = f_38;\n        if (m != 0) fn_0020b544(m, fn_0020d2bc(m, t), f, flags, k);','if (f_38 != 0) fn_0020b544(f_38, fn_0020d2bc(f_38, t), f, flags, k);','start(f_38, t, f, flags, k);'):
      for kt in ('u32 k','void* k'):
          ret,use={'A':('if (h != 0) { fn_00bc7830(h, this); return 1; }\n        return 1;','return q->play(t, f, !b, (KT)k);'),
           'B':('if (h == 0) return 1;\n        fn_00bc7830(h, this);\n        return 1;','return q->play(t, f, !b, (KT)k);'),
           'C':('if (h != 0) fn_00bc7830(h, this);\n        return 1;','return q->play(t, f, !b, (KT)k);'),
           'D':('if (h != 0) fn_00bc7830(h, this);\n        return 1;','q->play(t, f, !b, (KT)k);'),
           'E2':('if (h == 0) return;\n        fn_00bc7830(h, this);','q->play(t, f, !b, (KT)k);\n        return 1;'),
           'F2':('if (h == 0) return false;\n        fn_00bc7830(h, this);\n        return true;','if (q->play(t, f, !b, (KT)k)) return 1;'),
           'G':('if (h != 0) fn_00bc7830(h, this);','play(q, t, f, !b, (KT)k);'),
           'H2':('if (h == 0) return 1;\n        fn_00bc7830(h, this);\n        return 1;','return play(q, t, f, !b, (KT)k);')}[tail]
          rt='void' if tail in('E2','G') else 'int'
          m='''    static void start(void* m, const char* t, float f, u8 flags, KT) { if (m != 0) fn_0020b544(m, fn_0020d2bc(m, t), f, flags, k); }
    RT play(const char* t, float f, bool once, KT) {
        u32 flags = once;
        if (f <= 0.0f) flags |= 2;
        MT
        u32 h = g_scene->f_14;
        HH
    }
'''.replace('RT',rt).replace('HH',ret).replace('MT',mt).replace('KT',kt)
          glob='static inline '+rt+' play(model* q, const char* t, float f, bool once, '+kt+') { '+('return ' if rt=='int' else '')+'q->play(t, f, once, k); }\n'
          xt=XT.replace('u8 flags, int k','u8 flags, '+kt)
          E['004f8c78'].append('extern "C" {\n'+xt+'}\n'+'struct model {\n    char pad_0[56];\n    void* f_38;\n'+m+'};\n'+glob+ST+BODY.replace('int k = 0; float f = 0.0f; bool b = false;',init).replace('TT',use.replace('(KT)','('+kt[:-2]+')')))
TT7='''u8 flags = !b;
        if (f <= 0.0f) flags |= 2;
        void* m = q->f_38;
        if (m != 0) {
            motion* mo = (motion*)fn_0020d2bc(m, t);
            play_info i;
            fn_001ff440(&i);
            i.mo = mo;
            i.fade = f;
            if (mo != 0) {
                float len = mo->length();
                if (len > 0.0f) i.speed = d / len;
            }
            i.flags = flags;
            i.k = k;
            fn_0020abf0(m, &i);
        }
        u32 h = g_scene->f_14;
        if (h != 0) fn_00bc7830(h, q);'''
MO='''struct motion_data { char pad_0[56]; u16 first, last; char pad_3c[8]; float rate; };
struct motion { motion_data** data; float length() const { return LL; } };
struct play_info { motion* mo; u32 flags; float fade; float speed; u32 f_10; u8 k; char pad[11]; };
'''
B7=BODY.replace("int k = 0; float f = 0.0f; bool b = false;","float d = fn_0003fa18(++a);\n    int k = 0; float f = 0.0f; bool b = false;").replace('n > 4','n > 5').replace('n > 3','n > 4').replace('n > 2','n > 3')
add2('00507280',*[MO.replace('LL',l)+st(B7.replace('TT',x)) for l in ('((float)(*data)->last - (float)(*data)->first) / (*data)->rate * 30.0f','((*data)->last - (float)(*data)->first) / (*data)->rate * 30.0f') for x in (TT7,TT7.replace('i.mo = mo;\n            i.fade = f;','i.fade = f;\n            i.mo = mo;'))])
add2('005047f0',*[ST.replace('extern "C" ','')+'''struct handle_part { char pad_0[320]; vec3 pos; };
extern "C" int F(script_value* v) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    fn_0003f9e4(a);
    return 0;
}'''])
del E['005047f0']
for k in ('004f8c78','00507280'):
    E[k]=[x.replace('fn_00bc7830(u32 h,','fn_00bc7830(sound_bank* h,').replace('u32 h = g_scene->f_14;','sound_bank* h = g_scene->f_14;') for x in E[k]]
E['004f8c78']+=[x.replace('model* q = (model*)fn_0051387c(p);','model* const q = (model*)fn_0051387c(p);') for x in E['004f8c78'][-20:]]
E['004f9c0c']+=[x.replace('message m; __builtin_memset(&m, 0, 8); m.kind = 12;',r) for x in E['004f9c0c'] if '__builtin_memset(&m, 0, 8); m.kind = 12' in x for r in ('message m(12);',)]
E['004f9c0c']=[x.replace('u32 all[1]; }; u32 name; };','u32 all[1]; }; u32 name; message() {} message(int k) { all[0] = 0; name = 0; kind = k; } };') if 'm = {' not in x else x for x in E['004f9c0c']]
D.update(E)
for a,l in E.items():
    for i,b in enumerate(l): open(f'build/try/ca/{a}_{i}.cpp','w').write(H+('' if b.startswith(('static','struct','extern')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n')
json.dump(D,open(S+'bodies.json','w'))
