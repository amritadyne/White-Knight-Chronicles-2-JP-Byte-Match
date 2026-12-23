exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
HM=lambda H:H.replace('    named_cache b;      // 592\n    char pad_2[720 - 620];','    named_cache b;      // 592\n    char pad_2a[624 - 620];\n    named_cache f;      // 624\n    char pad_2[720 - 652];')
H=HM(H)
assert 'named_cache f;' in H
def gen(R):
    t=H+'''
struct target : any_object { char pad_4[60]; u32 f_40; };
struct blender { char pad_0[124]; float f_7c; };
struct __attribute__((aligned(8))) model { u32 f_0, f_4; char pad_8[48]; blender* f_38; char pad_3c[1008 - 60]; BITS };
extern "C" { model* model_of(void* p) asm(".fn_0051387c"); void fn_0020b544(blender* b, u32 id, float f, FT flags, KT k); void fn_00bc7830(sound_bank* h, u32 id); }
extern "C" int fn_004f8680(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    const char* t = fn_0003faac(a);
    ARGS
    actor* p = dynamic_cast<actor*>((any_object*)g_resources->a.get(hash(s)));
    if (p == 0) return 0;
    target* q = dynamic_cast<target*>((any_object*)g_resources->f.get(hash(t)));
    if (q == 0) return 0;
    model* m = model_of(p);
    M0
        FLAGS
        MF
        m->moved = 1;
        OBJ
    M1
    return 1;
}
'''
    t=t.replace('BITS',R(['u32 x0 : 26; u32 moved : 1; u32 x1 : 5;','unsigned long long x0 : 26; unsigned long long moved : 1; unsigned long long x1 : 37;'])).replace('FT',R(['u8','u32'])).replace('KT',R(['int','u32']))
    t=t.replace('ARGS',R(['int k = 0; float f = 0.0f; bool off = false; if (n > 2) k = fn_0003f9e4(++a); if (n > 3) f = fn_0003fa18(++a); if (n > 4) off = fn_0003f9e4(++a) != 0;','a++; int k = 0; float f = 0.0f; bool off = false; if (n > 2) k = fn_0003f9e4(a++); if (n > 3) f = fn_0003fa18(a++); if (n > 4) off = fn_0003f9e4(a) != 0;','int k = 0; float f = 0.0f; bool off = false; if (n > 2) { k = fn_0003f9e4(++a); if (n > 3) { f = fn_0003fa18(++a); if (n > 4) off = fn_0003f9e4(++a) != 0; } }','int k = 0; float f = 0.0f; bool off = false; if (n > 2) k = fn_0003f9e4(a + 1); if (n > 3) f = fn_0003fa18(a + 2); if (n > 4) off = fn_0003f9e4(a + 3) != 0;']))
    k=R([0,1]); t=t.replace('M0',['if (m != 0) {','if (m == 0) return 1;'][k]).replace('M1',['}',''][k])
    ft=R(['u32','u8','int'])
    t=t.replace('FLAGS',R([ft+' flags = !off; if (f <= 0.0f) flags |= 2;',ft+' flags = off ? 0 : 1; if (f <= 0.0f) flags |= 2;',ft+' flags = off ^ 1; if (f <= 0.0f) flags |= 2;',ft+' flags = 0; if (!off) flags |= 1; if (f <= 0.0f) flags |= 2;']))
    t=t.replace('MF',R(['blender* b = m->f_38; if (b != 0) { b->f_7c = 1.0f; fn_0020b544(b, q->f_40, f, flags, k); }','if (m->f_38 != 0) { m->f_38->f_7c = 1.0f; fn_0020b544(m->f_38, q->f_40, f, flags, k); }','if (m->f_38 != 0) { blender* b = m->f_38; b->f_7c = 1.0f; fn_0020b544(b, q->f_40, f, flags, k); }']))
    if R([0,1]): t=t.replace('blender* b = m->f_38; if (b','if (b').replace('        '+ft+' flags','        blender* b = m->f_38; '+ft+' flags') if 'blender* b = m->f_38; if (b' in t else t
    t=t.replace('OBJ',R(['u32* o = (u32*)fn_0016820c(g_scene->w, m->f_4); if (o != 0) { fn_001649cc(o, 16, 0); if (g_scene->f_14 != 0) fn_00bc7830(g_scene->f_14, *o); }','u32* o = (u32*)fn_0016820c(g_scene->w, m->f_4); if (o == 0) return 1; fn_001649cc(o, 16, 0); if (g_scene->f_14 != 0) fn_00bc7830(g_scene->f_14, *o);']))
    return pad(R,t)
