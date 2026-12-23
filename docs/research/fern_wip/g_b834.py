exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
def gen(R):
    vt=lambda idx,sig,tot: ''.join(f'virtual void m{i}(); ' if i not in idx else sig[idx.index(i)]+' ' for i in range(tot))
    it=R(['u32','void*'])
    t=H+'''
struct slot_ { u32 f_0; u32 f_4; };
struct holder { '''+vt([77,79,81],['virtual slot_* first(int k);','virtual slot_* second(int k);','virtual slot_* third(u8 i, int z, int k);'],82)+'''};
struct item { void* f_0; char pad_4[55]; u8 f_3b; bool f_3c; };
struct maker { '''+vt([49,60],['virtual void* owner_of(u32 id);','virtual item* make(u32 slot, u32 id, u32 key, int a, int b);'],61)+'''};
struct name_entry { char pad_0[36]; u32 f_24; char pad_28[20]; u32 f_3c; char pad_40[32]; u32 f_60; };
struct tables { char pad_0[68]; void* f_44; char pad_48[4]; void* f_4c; char pad_50[268 - 80]; void* f_10c; };
struct tab_holder { char pad_0[8]; tables* f_8; };
struct manager { char pad_0[108]; tab_holder* f_6c; };
extern manager* g_manager;
struct body6 { char pad_0[72]; u32 f_48; char pad_4c[185 - 76]; u8 x0 : 4; u8 follow : 1; u8 x1 : 3; };
struct info2 { u32 f_0; u32 x0 : 9; u32 hidden : 1; u32 x1 : 22; };
struct scene3 { void* f_0; world* w; };
extern u8 g_kind;
extern "C" { maker* fn_002e3f84(void* q); u32 fn_00331008(void* r); holder* fn_003a0cac(void* t, u32 id, int k); u32 fn_00330e4c(void* q); name_entry* fn_0043911c(void* t, u32 k); void fn_004683e8(void* t, u32 k, int z); void fn_004681e4(void* t, u32 k, int z); void fn_00467b0c(void* t, u32 k, int z); item* fn_002e59c8(void* q, u32 slot); void fn_00170ec4(world* w, item* i, u8 k, int a, int b, int c); void fn_004ecc5c(void* p, const char* s, bool on, bool found, bool shown, int a, int b); }
extern "C" int fn_004fb834(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    const char* t = fn_0003faac(a++);
    KT k = fn_0003f9e4(aX);
    ONX
    SC
    maker* mk = fn_002e3f84(q);
    body6* p = (body6*)g_resources->a.get(hash(s));
    if (p != 0) {
    u32 id = p->f_48;
    if (p->follow) { void* r = mk->owner_of(id); if (r != 0) id = fn_00331008(r); }
    IDT
    TABS
    holder* o = fn_003a0cac(tb->f_10c, id, 3);
    name_entry* e = 0;
    if (o == 0) { void* r = mk->owner_of(id); if (r != 0) { u32 z = fn_00330e4c(r); if (z != 0) e = fn_0043911c(names, z); } }
    INIT
    SWITCH
    bool found = true;
    item* i = fn_002e59c8(q, slot);
    if (i == 0) { i = mk->make(slot, id, key, 0, 0); if (i == 0) return 1; found = false; }
    bool shown;
    if (!i->f_3c || i->f_3b == 1) { i->f_3b = 2; fn_00170ec4(w, i, g_kind, 1, 11, 1); shown = false; }
    else shown = !((info2*)g_res.info)->hidden;
    fn_004ecc5c(i->f_0, t, on, found, shown, 0, 0);
    }
    return 1;
}
'''
    t=t.replace('KT',R(['int','u8','u32']))
    t=t.replace('ONX',R(['bool on = n > 3 && fn_0003f9e4(a + 1) != 0;','bool on = false; if (n > 3 && fn_0003f9e4(a + 1) != 0) on = true;','bool on = false; if (n > 3 && fn_0003f9e4(a + 1)) on = true;'])).replace('aX','a')
    t=t.replace('SC',R(['void* q = ((scene3*)g_scene)->f_0; world* w = ((scene3*)g_scene)->w;','scene3* sc = (scene3*)g_scene; void* q = sc->f_0; world* w = sc->w;','scene3* sc = (scene3*)g_scene; world* w = sc->w; void* q = sc->f_0;']),1)
    t=t.replace('IDT',R(['if (id == 0) return 1;']))
    t=t.replace('TABS',R(['tables* tb = g_manager->f_6c->f_8; void* names = tb->f_44; void* keys = tb->f_4c;','tables* tb = g_manager->f_6c->f_8; void* keys = tb->f_4c; void* names = tb->f_44;']))
    ini=R([0,1]); t=t.replace('INIT',['u32 slot = 0, key = 0;','u32 slot; u32 key;'][ini])
    kz=R([0,1])
    def C(sl,call,fld,fn):
        return f'''slot = {sl}; if (o != 0) {{ slot_* x = {call}; '''+['key = x != 0 ? x->f_4 : 0;','if (x != 0) key = x->f_4;' if ini==0 else 'if (x != 0) key = x->f_4; else key = 0;'][kz]+f''' }} else if (e != 0) {{ key = e->{fld}; if (key != 0) {fn}(keys, key, 1); }}'''+(' else key = 0;' if ini else '')
    a0=C('id + 1','o->first(3)','f_24','fn_004683e8'); a1=C('id + 2','o->second(3)','f_3c','fn_004681e4'); a2=C(R(['id + 3 + j','j + (id + 3)','id + j + 3']),'o->third(j, 0, 3)','f_60','fn_00467b0c')
    ks=R(['(u8)k','k'])
    d='slot = 0; key = 0; ' if ini else ''
    jt=R(['u8','u32']); 
    sw=R([f'switch ({ks}) {{ case 0: {a0} break; case 1: {a1} break; default: {{ {d}{jt} j = k - 2; if ((u8)j <= 1) {{ {a2} }} }} }}',f'if ({ks} == 0) {{ {a0} }} else if ({ks} == 1) {{ {a1} }} else {{ {jt} j = k - 2; if ((u8)j <= 1) {{ {a2} }}'+(' else { slot = 0; key = 0; }' if ini else '')+' }'])
    t=t.replace('SWITCH',sw)
    return pad(R,t)
