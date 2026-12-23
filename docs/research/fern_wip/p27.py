exec(open('/tmp/claude-0/s/551377546439/scratchpad/p26.py').read().split("\nif __name__")[0])
P25=E; E={}
VX='''struct scene3 { void* f_0; world* w; char pad_8[12]; sound_bank* f_14; char pad_18[176 - 24]; void* f_b0; void* f_b4; };
struct offset_info { u32 f_0; u32 bits; char pad_8[100]; bool f_6c; char pad_6d[3]; float x, y, z; };
struct vecq { simd v; vecq() {} vecq(float a, float b, float c) { set(a, b, c); }
    void set(float a, float b, float c) { float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; }
    void set(float a, float b, float c, float d) { float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; f[3] = d; }
    vecq& operator+=(const vecq& o) { v = __builtin_altivec_vaddfp(v, o.v); return *this; } };
struct tween { void* cur; void* from; void* to; u8 type, f_d, f_e; char pad_f[5]; float time; char pad_18[4]; float total; };
extern "C" { void fn_005249a4(tween* t); void* fn_004e113c(); void fn_00bc6460(sound_bank* h, handle_id* id, simd v); void fn_005128b4(void* p); void fn_00512c08(void* p, const char* s, void* id); void fn_004e0700(void* p, bool a, bool b);
void* fn_002e59c8(void* p, u32 id); void* fn_00331de4(void* q); void fn_00517068(void* p, void* x); void fn_00516ff0(void* p, const char* s); u32 fn_00330e4c(void* q); u32 fn_00330e9c(void* q); struct name_entry* fn_0043911c(void* t, u32 k);
u8 fn_00be83c4(void* p); void* fn_00be83e0(void* p); void fn_00166670(world* w, void* p, void* m, int a, int b); void fn_00525358(void* m, u32 id); void fn_005195fc(void* p, void* o); void fn_0051290c(void* p, const char* s); void fn_00518a40(void* o); }
'''
def TW(ty,*_): return ['/*%d%d*/'%(ty,i) for i in PN]
PN=(0,10,20,30,40,50)
import itertools
PQ=[q for q in itertools.permutations('yePtT') if q.index('y')<q.index('e')]
def tws(b):
    m=re.search(r'/\*(\d)(\d+)\*/',b)
    if not m: return b
    ty,v=m[1],int(m[2]); p='l->tw.cur = &l->cur; l->tw.from = &l->from; l->tw.to = &l->to;'; tm='l->tw.time = (float)k * 0.03f;'; to='l->tw.total = (float)k2 * 0.03f;'; y=f'l->tw.type = {ty};'; e='l->tw.f_e = 0;'
    x=' '.join({'y':y,'e':e,'P':p,'t':tm,'T':to}[c] for c in PQ[v])
    return b.replace('start(l->tw, &l->cur, &l->from, &l->to, k, k2);','fn_005249a4(&l->tw); '+x)
def put(a,*L):
    E[a]=['extern "C" {\n'+XT+'}\n'+XC+VX+ST.replace('extern "C" ','')+x for l in L for x in l]
LT2=lambda T,o:'struct lamp { union { struct { float x, y, z, w; }; float p[4]; }; fvec3 color; float f_1c; };\nstruct light { char pad_0[%d]; %s cur, from, to; tween tw; char pad_x[%d]; u32 f_138, f_13c; };\n'%(o,T,312-o-(3*(4 if T=='float' else 12))-32)
G='        void* m = ((scene3*)g_scene)->f_b0;\n'
put('004fc174',*[F1('',(AV,'    float f = fn_0003fa18(a);\n'),'d','''    light* l = (light*)o;
    if (l != 0) {
        a++;
        int k = fn_0003f9e4(a);
        int k2 = k;
        if (n > 3) k2 = fn_0003f9e4(a + 1);
'''+G+'''        void* g = fn_004e113c();
        if (m != 0 && g != 0) {
            '''+x+'''
        }
    }
'''+R1,LT2('float',64)+h) for h in TW(1,64,68,72) for x in ('lamp* t = (lamp*)fn_00525adc(m, l->f_138);\n            l->cur = t->f_1c;\n            l->from = t->f_1c;\n            l->to = f;\n            start(l->tw, &l->cur, &l->from, &l->to, k, k2);',)])
E['004fc174']=[x.replace('F(script_value* v)','F(script_value* v, int n)') for x in E['004fc174']]
AR='        script_value* a = v + 1;\n'
def Q(a,off,head,cur,ty='fvec3'):
    put(a,*[['%s%sextern "C" int F(script_value* v, int n) {\n%s\n%s\n    return 1;\n}'%(LT2(ty,off),h,head,cur)] for h in TW(3,0,0,0)])
XYZK=lambda ind,x='a':''.join(f'{ind}float {c} = fn_0003fa18({x}++);\n' for c in 'xyz')+f'{ind}int k2 = fn_0003f9e4({x});\n{ind}int k = k2;\n{ind}if (n > 5) k2 = fn_0003f9e4({x} + 1);\n'
HD='    const char* s = fn_0003faac(v);\n    light* l = (light*)g_resources->d.get(hash(s));\n    if (l != 0) {\n        script_value* a = v + 1;\n'+XYZK('        ')
Q('004f551c',244,HD+G+'        void* g = fn_004e113c();\n        if (m != 0 && g != 0) {\n            l->from = l->cur;\n            l->to = fvec3(x, y, z);\n            start(l->tw, &l->cur, &l->from, &l->to, k, k2);\n        }\n    }','')
Q('004fc760',176,HD+G+'        void* g = fn_004e113c();\n        if (m != 0 && g != 0) {\n            lamp* t = (lamp*)fn_00525adc(m, l->f_138);\n            l->cur = fvec3(t->x, t->y, t->z);\n            l->from = fvec3(t->x, t->y, t->z);\n            l->to = fvec3(x, y, z);\n            start(l->tw, &l->cur, &l->from, &l->to, k, k2);\n        }\n    }','')
Q('004fd110',108,'    script_value* a = v + 1;\n    const char* s = fn_0003faac(v);\n'+XYZK('    ')+'    light* l = (light*)g_resources->d.get(hash(s));\n    if (l != 0) {\n'+G+'        if (m != 0) {\n            lamp* t = (lamp*)fn_00525adc(m, l->f_138);\n            l->cur = t->color;\n            l->from = t->color;\n            l->to = fvec3(x / 255.0f, y / 255.0f, z / 255.0f);\n            start(l->tw, &l->cur, &l->from, &l->to, k, k2);\n        }\n    }','')
OF='''    offset_info* i = (offset_info*)g_res.info;
    if (i->f_6c) { vecq d; d.set(i->x, i->y, i->z); p += d; }
'''
put('005008c0',*[F1('',(AV,Fx('x','y','z')+'    vecq p'+c+'\n'+OF),'b','''    if (o == 0) return 0;
    handle_id id = o->id;
    sound_bank* h = g_scene->f_14;
    if (id.a != 0) fn_00bc6460(h, &id, p.v);
'''+R1) for c in ('; p.set(x, y, z);','(x, y, z);')])

C1='l->cur = fvec3(t->x, t->y, t->z);\n            l->from = fvec3(t->x, t->y, t->z);'
LL=[]
for b in E['004fc760'][::1]:
    k=b.rfind('extern "C" int F(')
    for d,x in (('static inline fvec3 v3(const lamp& q) { fvec3 r; r.x = q.x; r.y = q.y; r.z = q.z; return r; }','l->cur = v3(*t); l->from = v3(*t);'),
      ('static inline fvec3 v3(const lamp& q) { return fvec3(q.x, q.y, q.z); }','l->cur = v3(*t); l->from = v3(*t);'),
      ('static inline fvec3 v3(const lamp& q) { fvec3 r; r.f[0] = q.p[0]; r.f[1] = q.p[1]; r.f[2] = q.p[2]; return r; }','l->cur = v3(*t); l->from = v3(*t);'),
      ('struct fv4 : fvec3 { fv4(const float* q) { x = q[0]; y = q[1]; z = q[2]; } };','l->cur = fv4(t->p); l->from = fv4(t->p);'),
      ('struct fv4 : fvec3 { fv4(const lamp& q) { x = q.x; y = q.y; z = q.z; } };','l->cur = fv4(*t); l->from = fv4(*t);'),
      ('','fvec3 b, c; c.x = t->x; c.y = t->y; c.z = t->z; l->cur = c; b.x = t->x; b.y = t->y; b.z = t->z; l->from = b;'),
      ('','fvec3 b, c; c.f[0] = t->p[0]; c.f[1] = t->p[1]; c.f[2] = t->p[2]; l->cur = c; b.f[0] = t->p[0]; b.f[1] = t->p[1]; b.f[2] = t->p[2]; l->from = b;')):
        LL.append((b[:k]+d+'\n'+b[k:]).replace(C1,x))
E['004fc760']+=LL

E['005008c0']=[x.replace('g_resources->','g_res.set->') for x in E['005008c0']]
put('004f901c',*[F1('',(AV,Fx('x','y','z')),'a','''    void* w = as_actor(o);
    if (w == 0) return 0;
    vecq p'''+c+'\n'+OF+'''    mover* q = (mover*)fn_0051387c(w);
    if (q != 0) q->move(p, q->speed);
'''+R1,'struct mover { '+''.join(f'virtual void m{i}(); ' for i in range(20))+'virtual void move(const vecq& p, float s); char pad_4[308]; float speed; };\n') for c in ('; p.set(x, y, z);','(x, y, z);','; p.set(x, y, z);//D')])
E['004f901c']=[(x.replace('vecq p;','vecq d, p;').replace('vecq d; d.set','d.set') if '//D' in x else x).replace('g_resources->','g_res.set->') for x in E['004f901c']]
put('005047f0',*[F1('',('','    fn_0003f9e4(v + 1);\n'),'e','''    if (o == 0) return 0;
    '''+gg+'''
    char* m = (char*)g_res.set->f_8;
    if (((group*)o)->kind == 1) fn_00512c08(m, s, &o->id);
    else {
'''+OF.replace('p += d;','__builtin_altivec_stvx((__vector signed int)d.v, 320, (int*)m);')+'''        fn_005128b4(m);
    }
    '''+x+'\n'+R1,'struct spot { char pad_0[320]; simd pos; };\nstruct group { char pad_0[136]; u8 kind; };\nstruct flag_info { u32 f_0; u32 x0 : 10; u32 a : 1; u32 b : 1; u32 x1 : 20; };\n') for gg in ('','game_globals* g = &g_res;') for x in ('flag_info* f = (flag_info*)g_res.info;\n    if (f->a || f->b) fn_004e0700(f, f->a, f->b);','flag_info* f = (flag_info*)g_res.info;\n    bool a = f->a, b = f->b;\n    if (a || b) fn_004e0700(f, a, b);','flag_info* f = (flag_info*)g_res.info;\n    int a = f->a, b = f->b;\n    if (a != 0 || b != 0) fn_004e0700(f, a, b);')])
E['005047f0']=[(re.sub(r'(?<=g = &g_res;)(.*)',lambda m:m[1].replace('g_res.','g->'),x,flags=re.S) if 'g = &g_res;' in x else x).replace('g_resources->','g_res.set->') for x in E['005047f0']]
put('001bfb40',*[['''struct setting { u32 id; union { int i; float f; }; };
struct param { u32 f_0; int type; char pad_8[32]; float lo, hi; int i; float f; };
struct params { named_cache c; char pad_x[56 - sizeof(named_cache)]; int def; };
struct statics { char pad_0[688]; bool once; char pad_1[7]; u32 key; };
extern statics g_statics;
extern hasher g_hasher2;
extern const char g_name[];
extern "C" void fn_001bc168(params* p);
extern "C" void F(params* p, setting* s, int n, int init) {
    if (init != 0) fn_001bc168(p);
    for (int i = 0; i != n; i++, s++) {
        if (!g_statics.once) { g_statics.key = fn_000769b4(&g_hasher2, g_name, 0, -1, 0, 0); g_statics.once = true; }
        if (s->id == g_statics.key) p->def = s->i;
        else {
            param* q = (param*)p->c.get(s->id);
            if (q != 0) {
                '''+x+'''
            }
        }
    }
}'''] for x in ('if (q->type >= 6 && q->type <= 12) q->i = s->i;\n                else {\n                    if (q->type != 3) { if (s->f < q->lo) s->f = q->lo; else if (s->f > q->hi) s->f = q->hi; }\n                    q->f = s->f;\n                }','switch (q->type) { case 6: case 7: case 8: case 9: case 10: case 11: case 12: q->i = s->i; break; case 3: q->f = s->f; break; default: if (s->f < q->lo) s->f = q->lo; else if (s->f > q->hi) s->f = q->hi; q->f = s->f; }')])
put('004f96a8',*[['''struct name_entry { u32 f_0, f_4; const char* f_8; };
struct tbl { char pad_0[68]; void* f_44; };
struct tbls { char pad_0[8]; tbl* f_8; };
struct frame2 { char pad_0[108]; tbls* f_6c; };
extern "C" int F(script_value* v, int n) {
    const char* s = fn_0003faac(v);
    const char* t = 0;
    if (n > 1) t = fn_0003faac(v + 1);
    named_object* p = (named_object*)as_actor(g_res.set->a.get(hash(s)));
    void* q = fn_002e59c8(((scene3*)g_scene)->f_0, p->f_48);
    '''+qn+'''    if (q != 0) {
        void* x = fn_00331de4(q);
        if (x != 0) {
            fn_00517068((char*)g_res.set + 256, x);
            if (t == 0) {
                tbls* a = ((frame2*)g_frame)->f_6c;
                if (a != 0 && a->f_8 != 0 && a->f_8->f_44 != 0) {
                    void* b = a->f_8->f_44;
                    name_entry* e = fn_0043911c(b, fn_00330e4c(q));
                    '''+y+'''
                }
            }
            fn_00516ff0((char*)g_res.set + 256, t);
        }
    }
    return 1;
}'''] for y in ('if (e == 0) e = fn_0043911c(b, fn_00330e9c(q));\n                    if (e != 0) t = e->f_8;','if (e != 0) t = e->f_8;\n                    else { e = fn_0043911c(b, fn_00330e9c(q)); if (e != 0) t = e->f_8; }') for qn in ('','if (q == 0) return 1;\n')])
put('004fa420',*[['''struct slot { u32 f_0, f_4, f_8; bool f_c; };
struct body { char pad_0[52]; struct { char pad_0[76]; u32 slots[19]; }* f_34; };
struct node2 { body* b; };
extern "C" int F(script_value* v) {
    const char* s = fn_0003faac(v);
    '''+w+'''
    named_object* o = g_resources->a.get(hash(s));
    if (o == 0) return 0;
    node2* q = (node2*)fn_0016820c(w, o->f_48);
    if (q == 0) return 0;
    script_value* a = v + 1;
    int k = 19;
    switch (fn_0003f9e4(a)) { case 0: k = 11; break; case 1: k = 12; break; case 2: k = 13; break; case 3: k = 14; break; case 4: k = 15; break; case 5: k = 16; break; case 6: k = 17; break; case 7: k = 18; break; }
    if (q->b->f_34 != 0 && k <= 18) {
        void* h = &q->b->f_34->slots[k];
        if (fn_00be83c4(h)) {
            slot* e = (slot*)fn_00be83e0(h);
            if (e != 0) e->f_c = fn_0003f9e4(a + 1) != 0;
        }
    }
    return 1;
}'''] for w in ('world* w = g_scene->w;',)])
for a,five in (('004facd0',1),('004fb064',0)):
    put(a,*[['''union attach { struct { u16 slot; u32 id; }; u32 w[2]; attach() {} attach(int) { w[0] = 0; w[1] = 0; } attach(int, int) { w[1] = 0; w[0] = 0; } };
struct world2 { char pad_0[6716]; u32 f_1a3c; };
'''+('' if five else '')+'''extern "C" int F(script_value* v) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    int k = fn_0003f9e4(a++);
    const char* t = fn_0003faac(a);
    world* w = g_scene->w;
    named_object* o = g_resources->a.get(hash(s));
    if (o == 0) return 0;
    '''+i+'''
    switch ((u8)k) { case 0: m.slot = 11; break; case 1: m.slot = 12; break; case 2: m.slot = 13; break; case 3: m.slot = 14; break; case 4: m.slot = 15; break; case 5: m.slot = 16; break; case 6: m.slot = 17; break; case 7: m.slot = 18; break; }
    m.id = hash(t);
    void* q = fn_0016820c(w, o->f_48);
    if (q == 0) return 0;
    ((world2*)w)->f_1a3c = 0;
    '''+('fn_00166670(w, q, &m, 1, 1);' if five else 'fn_00166670(w, q, &m, 1, 0);')+'''
    return 1;
}'''] for i in ('attach m(0);','attach m(0, 0);','attach m; m.w[0] = m.w[1] = 0;','attach m; for (int i = 0; i < 2; i++) m.w[i] = 0;')])
put('005027c0',*[F1('',(AV,Fx('x','y').replace('(a);','(a++);')+'    int k = fn_0003f9e4(a);\n'),'c','''    eff* e = (eff*)as_effect(o);
    if (e == 0) return 0;
    fvec2 c, p, h;
    p.x = x; p.y = y;
    if (e->f_1a4) {
        p.x = p.x / ((float*)g_frame)[1];
        p.y = p.y / ((float*)g_frame)[2];
        c = e->f_130;
        h.x = c.x * 0.5f; h.y = c.y * 0.5f;
        '''+z+'''
    }
    '''+w+'''
'''+R1,'struct eff { char pad_0[284]; fvec2 f_11c; FLD fvec2 f_130; char pad_138[108]; u8 f_1a4; };\n') for z in ('p.x += 0.5f - h.x; p.y += 0.5f - h.y;',) for w in ('e->f_11c = p; e->f_124 = (float)(u32)k * 0.03f; e->f_128 = 0; e->f_12c = 1;','e->f_12c = 1; e->f_128 = 0; e->f_11c = p; e->f_124 = (float)(u32)k * 0.03f;','e->f_12c = 1; e->f_11c = p; e->f_128 = 0; e->f_124 = (float)(u32)k * 0.03f;')])
put('00503cc0',*[F1('',(AV,Fx('x','y')),'c','''    eff* e = (eff*)as_effect(o);
    if (e == 0) return 0;
    if (e->f_1a4) {
        x = x / ((float*)g_frame)[1]; y = y / ((float*)g_frame)[2];
        fvec2 c = e->f_130;
        fvec2 h;
        h.x = c.x * 0.5f; h.y = c.y * 0.5f;
        '''+z+'''
    }
    '''+w+'\n'+R1,'struct eff { char pad_0[276]; fvec2 f_114, f_11c; char pad_124[12]; fvec2 f_130; char pad_138[108]; u8 f_1a4; };\n') for z in ('x += 0.5f - h.x; y += 0.5f - h.y;','y += 0.5f - h.y; x += 0.5f - h.x;') for w in ('e->f_114.x = x; e->f_114.y = y; e->f_11c = e->f_114;','e->f_114.y = y; e->f_114.x = x; e->f_11c.x = e->f_114.x; e->f_11c.y = e->f_114.y;')])
put('00503700',*[F1('',(AV,Fx('x','y','z','w')),'c','''    char* e = (char*)as_effect(o);
    if (e == 0) return 0;
    '''+x+'\n'+R1) for x in ('vecq q; q.set(x, y, z, w); fn_000cd234(e + 64, &q);',)])
put('00c2b634',*[['''struct light { char pad_0[312]; u32 f_138, f_13c; };
struct lamp_ref { u32 f_0, f_4; char pad_8[24]; u32 f_20; };
extern "C" int F(lamp_ref* t) {
    void* m = ((scene3*)g_scene)->f_b0;
    if (m != 0) fn_00525358(m, t->f_4);
    light* l = (light*)g_resources->d.get(t->f_20);
    if (l != 0) { '''+x+''' }
    return 1;
}'''] for x in ('l->f_13c = -1; l->f_138 = -1;','l->f_138 = -1; l->f_13c = -1;')])
put('004f42c4',*[['''struct group { char pad_0[32]; void* f_20; };
extern "C" int F(script_value* v) {
    const char* s = fn_0003faac(v);
    group* o = (group*)g_res.set->e.get(hash(s));
    if (o == 0) return 0;
    if (o->f_20 != 0) fn_005195fc(o->f_20, o);
    fn_0051290c(g_res.set->f_8, s);
    '''+x+'''
    return 1;
}'''] for x in ('fn_00518a40(g_res.set->e.get(hash(s)));','named_cache* c = &g_res.set->e; fn_00518a40(c->get(hash(s)));','named_cache& c = g_res.set->e; fn_00518a40(c.get(hash(s)));','named_object* q = g_res.set->e.get(hash(s)); fn_00518a40(q);')])
LL=[]
for b in E['001bfb40']:
    b=b.replace('g_statics.key)','key)').replace("if (!g_statics.once) { g_statics.key = fn_000769b4(&g_hasher2, g_name, 0, -1, 0, 0); g_statics.once = true; }",'static u32 key = fn_000769b4(&g_hasher2, g_name, 0, -1, 0, 0);').replace('param* q = (param*)p->c.get(s->id);\n            if (q != 0) {','cache_entry* e = p->c.lookup(s->id);\n            if (e != 0) {\n                param* q = (param*)e->value;')
    LL.append(b)
    c=b.replace('i++, s++) {','i++) {\n        setting* t = &s[i];').replace('s->','t->')
    LL+=[c,b.replace('i++, s++) {','i++, s++) {\n        setting& t = *s;').replace('s->f','t.f').replace('s->i','t.i')]
E['001bfb40']=LL
import os
def lam(b):
    r=[b]; s='lamp* t = (lamp*)fn_00525adc(m, l->f_138);'
    if s in b:
        return r; k=0
        d='extern "C" lamp* lampp(void*, u32) asm(".fn_00525adc");\nextern "C" lamp& lampr(void*, u32) asm(".fn_00525adc");\nextern "C" u32 lampu(void*, u32) asm(".fn_00525adc");\nstruct lights { lamp* get(u32 id) { return lampp(this, id); } lamp& ref(u32 id) { return *lampp(this, id); } };\nstatic inline fvec3 color_of(const lamp& t) { return t.color; }\nstatic inline const fvec3& color_at(void* m, u32 id) { return lampp(m, id)->color; }\nstruct lamp_h { u32 p; lamp* operator->() const { return (lamp*)p; } };\n'
        for x in ('lamp* t = lampp(m, l->f_138);','lamp& t = lampr(m, l->f_138);','lamp* t = (lamp*)lampu(m, l->f_138);','u32 t = lampu(m, l->f_138);','lamp* t = ((lights*)m)->get(l->f_138);','lamp& t = ((lights*)m)->ref(l->f_138);','const lamp* t = lampp(m, l->f_138);','lamp_h t = { lampu(m, l->f_138) };','int t = fn_00525adc(m, l->f_138);','volatile lamp* t = lampp(m, l->f_138);'):
            y=(b[:k]+d+b[k:]).replace(s,x)
            if '& t' in x: y=y.replace('t->','t.')
            if x.startswith(('u32 t','void* t')): y=y.replace('t->','((lamp*)t)->')
            r.append(y)
    return r
def fl(b):
    if 'FLD' not in b: return [b]
    U_=lambda s,n: 'union { %s; char u%d[4]; };'%(s,n)
    f=['float f_124','u32 f_128','u8 f_12c']
    return [b.replace('FLD',' '.join(U_(x,i) if m>>i&1 else x+(';' if i<2 else '; char pad_12d[3];') for i,x in enumerate(f))) for m in range(8)]
for a in E: E[a]=[z for y in E[a] for z in fl(y)]
for a in E: E[a]=[y for b in E[a] for y in lam(tws(b))]
for a,l in E.items(): D[a]=l; U[a]=[y for b in l for y in dict.fromkeys((typed(dyn(b)),dyn(b)))]
U={a:l for a,l in U.items() if not os.path.exists(S+f'ok/{a}.cpp')}
if __name__=='__main__': wr2(U); print(' '.join(a for a in E if a in U))
