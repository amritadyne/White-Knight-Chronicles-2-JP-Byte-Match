exec(open('/tmp/claude-0/s/551377546439/scratchpad/p22.py').read())
E={}
FE='''struct fader { char pad_0[29]; u8 f_1d; char pad_1e[362]; u8 f_188, f_189; char pad_18a[2]; union { float time; u32 time_i; }; union { float span; u32 span_i; }; union { float level; u32 level_i; };
FM};
static inline fader* as_fader(named_object* o) { return o != 0 ? (fader*)fn_00bc3e60(o, &g_type_a, &g_type_b, 0) : 0; }
'''
FB='''extern "C" int F(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    bool restart = true;
    int t = fn_0003f9e4(a);
    if (n > 2) restart = fn_0003f9e4(a + 1) != 0;
    named_object* o = g_resources->c.get(hash(s));
    fader* e = as_fader(o);
    if (e == 0) return 0;
    CC
    return 1;
}'''
add('005033bc',*[FE.replace('FM','void fade_in(u32 t, bool restart) {'+b+'}\n')+FB.replace('CC',c) for c in ('e->f_1d = 1; e->fade_in(t, restart);',) for b in (
 'if (level < 0.0f || restart) level = 0.0f; if (level < 1.0f) { float d = (float)t * 0.03f; if (d > 0.0f) { f_189 = 1; f_188 = 1; span = d; time = d * level; return; } } f_189 = 0; f_188 = 0; time_i = 0; span_i = 0; level = 1.0f;',
 'if (level < 0.0f || restart) level = 0.0f; if (level < 1.0f) { float d = (float)t * 0.03f; if (d > 0.0f) { f_188 = 1; f_189 = 1; span = d; time = d * level; return; } } f_188 = 0; f_189 = 0; level = 1.0f; time_i = 0; span_i = 0;',
 'if (level < 0.0f || restart) level = 0.0f; float d = (float)t * 0.03f; if (level >= 1.0f || !(d > 0.0f)) { f_188 = 0; f_189 = 0; level = 1.0f; time_i = 0; span_i = 0; } else { f_188 = 1; f_189 = 1; span = d; time = d * level; }')])
add('00503074',*[FE.replace('FM','void fade_out(u32 t, bool restart) {'+b+'}\n')+FB.replace('CC',c) for c in ('e->f_1d = 1; e->fade_out(t, restart);',) for b in (
 'if (level > 1.0f || restart) level = 1.0f; if (level > 0.0f) { float d = (float)t * 0.03f; if (d > 0.0f) { f_188 = 2; f_189 = 1; span = d; time = d * (1.0f - level); return; } } f_188 = 2; f_189 = 2; time_i = 0; span_i = 0; level_i = 0;',
 'if (level > 1.0f || restart) level = 1.0f; if (level > 0.0f) { float d = (float)t * 0.03f; if (d > 0.0f) { f_188 = 2; f_189 = 1; span = d; time = d * (1.0f - level); return; } } f_188 = 2; f_189 = 2; level_i = 0; time_i = 0; span_i = 0;')])
add('004f5b44',*['''struct lens { char pad_0[409]; u8 f_199; char pad_19a[2]; float f_19c; };
struct body { char pad_0[172]; float f_ac; };
struct node0 { body* b; };
extern "C" int F(script_value* v, int n) {
    if (n <= 0) return 0;
    int on = fn_0003f9e4(v);
    lens* e = (lens*)g_res.set->f_8;
    if (e == 0) return 0;
    e->f_199 = on != 0;
    if (on == 0) return 1;
    world* w = g_scene->w;
    script_value* a = v + 1;
    float sum = 0.0f;
    u32 count = 0;
    for (int i = 1; i < n; i++) {
        const char* s = fn_0003faac(a);
        a++;
        named_object* o = g_res.set->a.get(hash(s));
        if (o != 0) {
            node0* p = (node0*)fn_0016820c(w, o->f_48);
            if (p != 0) { body* b = p->b; if (b != 0) { count++; sum += b->f_ac; } }
        }
    }
    CC
    return 1;
}'''.replace('CC',c) for c in ('if (count != 0) e->f_19c = sum / (float)count - 1.0f; else e->f_19c = 0.0f;','float x = 0.0f; if (count != 0) x = sum / (float)count - 1.0f; e->f_19c = x;','e->f_19c = count != 0 ? sum / (float)count - 1.0f : 0.0f;')])
add('004f9364',*[ST.replace('extern "C" ','')+'''struct view { char pad_0[1480]; unsigned long long p : 37; unsigned int locked : 1; unsigned long long q : 26; };
struct actor { char pad_0[29]; u8 f_1d; };
struct shape { u32 f_0; u32 f_4; };
struct body { char pad_0[1008]; unsigned long long p : 63; unsigned long long shown : 1; };
struct node0 { body* b; };
extern "C" int F(script_value* v) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    int on = fn_0003f9e4(a);
    if (((view*)g_scene->f_2c)->locked && on == 0) return 1;
    named_object* o = g_resources->a.get(hash(s));
    actor* p = (actor*)as_actor(o);
    CC
}'''.replace('CC',c) for c in ('''if (p != 0) {
        p->f_1d = on != 0;
        shape* q = (shape*)fn_0051387c(p);
        if (q != 0) {
            node0* m = (node0*)fn_0016820c(g_scene->w, q->f_4);
            if (m != 0) {
                fn_001649cc(m, 4096, on == 0);
                body* b = m->b;
                if (b != 0) b->shown = on != 0;
            }
        }
        return 1;
    }
    return 0;''','''if (p == 0) return 0;
    p->f_1d = on != 0;
    shape* q = (shape*)fn_0051387c(p);
    if (q == 0) return 1;
    node0* m = (node0*)fn_0016820c(g_scene->w, q->f_4);
    if (m == 0) return 1;
    fn_001649cc(m, 4096, on == 0);
    body* b = m->b;
    if (b == 0) return 1;
    b->shown = on != 0;
    return 1;''')])
def fades(a,name,clip,past,go,done):
    L=[]
    for sh in ('CLIP if (PAST) { DONE return RV0; } float d = (float)t * 0.03f; if (!(d > 0.0f)) { DONE return RV0; } GO return RV1;',
      'CLIP if (!(PAST)) { float d = (float)t * 0.03f; if (!(!(d > 0.0f))) { GO return RV1; } } DONE return RV0;',
      'CLIP float d; if (PAST || (d = (float)t * 0.03f) <= 0.0f) { DONE return RV0; } GO return RV1;',
      'CLIP float d; if (PAST || !((d = (float)t * 0.03f) > 0.0f)) { DONE } else { GO } return RV0;',
      'CLIP float d; if (!(PAST) && (d = (float)t * 0.03f) > 0.0f) { GO } else { DONE } return RV0;',
      'CLIP if (!(PAST)) { float d = (float)t * 0.03f; if (d > 0.0f) { GO return RV1; } } DONE return RV0;'):
        for rt in ('void','bool','int'):
            m=sh.replace('CLIP',clip).replace('PAST',past).replace('GO',go).replace('DONE',done)
            m=m.replace(' RV0','').replace(' RV1','') if rt=='void' else m.replace('RV0','0').replace('RV1','1')
            for u in ('e->f_1d = 1; e->N(t, restart);','return e->N(t, restart), 1;'):
                mm=('f_1d = 1; ' if u.startswith('return') else '')+m
                L.append(FE.replace('FM',rt+' N(u32 t, bool restart) {'+mm+'}\n')+FB.replace('CC',u))
    add(a,*[x.replace(' N(','  '+name+'(').replace('->N(','->'+name+'(') for x in L])

import itertools
def fades2(a,name,clip,past,go,dones):
    L=[]
    for sh in ('CLIP if (!(PAST)) { float d = (float)t * 0.03f; if (d > 0.0f) goto on; } DONE return RV0; on: GO return RV1;',
      'CLIP float d; if (!(PAST)) { d = (float)t * 0.03f; if (d > 0.0f) { GO return RV1; } } DONE return RV0;',
      'CLIP if (!(PAST)) { float d = (float)t * 0.03f; if (!(!(d > 0.0f))) { GO return RV1; } } DONE return RV0;',
      'CLIP if (PAST) { DONE return RV0; } float d = (float)t * 0.03f; if (!(d > 0.0f)) { DONE return RV0; } GO return RV1;'):
      for done in dones:
        for rt in ('void','bool'):
            m=sh.replace('float d = (float)t * 0.03f; if (d > 0.0f) goto on; } DONE return RV0; on: GO','d = (float)t * 0.03f; if (d > 0.0f) goto on; } DONE return RV0; on: GO').replace('CLIP if (!(PAST)) { d =','CLIP float d; if (!(PAST)) { d =')
            m=m.replace('CLIP',clip).replace('PAST',past).replace('GO',go).replace('DONE',done)
            m=m.replace(' RV0','').replace(' RV1','') if rt=='void' else m.replace('RV0','0').replace('RV1','1')
            L.append(FE.replace('FM',rt+' N(u32 t, bool restart) {'+m+'}\n').replace(' N(',' '+name+'(')+FB.replace('CC','e->f_1d = 1; e->'+name+'(t, restart);'))
    add(a,*L)

def fades3(a,clip,clip2,past,go,done):
    L=[]
    for c in (clip,clip2):
      for sh in ('e->f_1d = 1; CLIP if (NOTPAST) { float d = (float)(u32)t * 0.03f; if (d > 0.0f) { GO return 1; } } DONE return 1;',
        'e->f_1d = 1; CLIP if (NOTPAST) { float d = (float)(u32)t * 0.03f; if (d > 0.0f) { GO return 1; } } DONE',
        'e->f_1d = 1; CLIP float d; if (NOTPAST && (d = (float)(u32)t * 0.03f) > 0.0f) { GO } else { DONE } return 1;',
        'e->f_1d = 1; CLIP float d; if (NOTPAST && (d = (float)(u32)t * 0.03f) > 0.0f) { GO return 1; } DONE return 1;',
        'e->f_1d = 1; CLIP if (NOTPAST) { u32 z = t; float d = z * 0.03f; if (d > 0.0f) { GO return 1; } } DONE return 1;',
        'e->f_1d = 1; CLIP if (NOTPAST) { if (e->start(t * 0.03f)) return 1; } DONE return 1;',
        'e->f_1d = 1; CLIP if (NOTPAST && e->start((u32)t * 0.03f)) return 1; DONE return 1;',
        'e->f_1d = 1; CLIP if (!(NOTPAST && e->start((u32)t * 0.03f))) { DONE } return 1;'):
        import re
        ex=lambda s:re.sub(r'\b(level_i|level|time_i|time|span_i|span|f_188|f_189)\b',r'e->\1',s)
        b=sh.replace('CLIP',ex(c)).replace('NOTPAST',ex(past)).replace('GO',ex(go)).replace('DONE',ex(done))
        L.append(FE.replace('FM','    bool start(float d) { if (d > 0.0f) { '+go+' return true; } return false; }\n')+FB.replace('CC',b))
    L+=[x.replace('if (e == 0) return 0;','if (e != 0) {').replace('return 1;\n}','return 1; }\n    return 0;\n}') for x in L]
    add(a,*L)
fades3('005033bc','if (level < 0.0f || restart) level = 0.0f;','if (restart || level < 0.0f) level = 0.0f;','level < 1.0f','f_189 = 1; f_188 = 1; span = d; time = d * level;','f_188 = 0; time_i = 0; span_i = 0; f_189 = 0; level = 1.0f;')
fades3('00503074','if (level > 1.0f || restart) level = 1.0f;','if (restart || level > 1.0f) level = 1.0f;','level > 0.0f','f_188 = 2; f_189 = 1; span = d; time = d * (1.0f - level);','f_188 = 2; f_189 = 2; level_i = 0; time_i = 0; span_i = 0;')
E['004f5b44']=[x.replace('i < n','i != n').replace('fn_0003faac(a);\n        a++;',y) for x in E['004f5b44'] for y in ('fn_0003faac(a++);','fn_0003faac(a);\n        a++;','fn_0003faac(next_arg(a));')]
E['004f5b44']=[x.replace('extern "C" int','static inline script_value* next_arg(script_value*& a) { script_value* r = a; a = r + 1; return r; }\nextern "C" int',1) for x in E['004f5b44']]
L=[]
for x in E['004f9364']:
    x=x.replace('unsigned long long p : 63; unsigned long long shown : 1;','unsigned long long shown : 1; unsigned long long p : 63;')
    for q in ('named_object* o = g_resources->a.get(hash(s));\n    actor* p;\n    if (o != 0 && (p = (actor*)fn_00bc3e60(o, &g_type_a, &g_type_c, 0)) != 0) {','actor* p = (actor*)as_actor(g_resources->a.get(hash(s)));\n    if (p != 0) {'):
        y=x.replace('named_object* o = g_resources->a.get(hash(s));\n    actor* p = (actor*)as_actor(o);\n    if (p != 0) {',q)
        for z in ('if (locked(g_scene->f_2c) && on == 0) return 1;','if (g_scene_locked() && !on) return 1;','if (((view*)g_scene->f_2c)->locked && on == 0) return 1;'):
            w=y.replace('if (((view*)g_scene->f_2c)->locked && on == 0) return 1;',z).replace('extern "C" int','static inline bool locked(void* p) { return ((view*)p)->locked; }\nstatic inline int g_scene_locked() { return ((view*)g_scene->f_2c)->locked; }\nextern "C" int',1)
            L+=[w,w.replace('unsigned long long p : 37; unsigned int locked : 1; unsigned long long q : 26;','unsigned long long p : 37; unsigned long long locked : 1; unsigned long long q : 26;'),w.replace('unsigned long long p : 37; unsigned int locked : 1; unsigned long long q : 26;','u32 x; u32 p : 5; u32 locked : 1; u32 q : 26;').replace('struct view','struct __attribute__((aligned(8))) view')]
E['004f9364']=[x.replace('fn_001649cc(','fn_001649ccb(').replace('struct view','x',0) for x in L]
E['004f9364']=['extern "C" void fn_001649ccb(void* p, int flag, bool on) asm(".fn_001649cc");\n'+x for x in E['004f9364']]
E['004f5b44']+=[x.replace(a,b) for x in E['004f5b44'][:6] for a,b in (('float sum = 0.0f;\n    u32 count = 0;','u32 count = 0;\n    float sum = 0.0f;'),('script_value* a = v + 1;\n    float sum = 0.0f;\n    u32 count = 0;','u32 count = 0;\n    float sum = 0.0f;\n    script_value* a = v + 1;'),('world* w = g_scene->w;\n    script_value* a = v + 1;','script_value* a = v + 1;\n    world* w = g_scene->w;'),('u32 count = 0;','int count = 0;'))]
D.update(E)
for a,l in E.items():
    for i,b in enumerate(l): open(f'build/try/ca/{a}_{i}.cpp','w').write(H+('' if b.startswith(('static','struct','extern')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n')
json.dump(D,open(S+'bodies.json','w'))
