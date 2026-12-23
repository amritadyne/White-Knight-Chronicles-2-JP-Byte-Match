exec(open('/tmp/claude-0/s/551377546439/scratchpad/p23.py').read())
E={}
import struct as _s
XB='''extern "C" {
'''+XT+'''void fn_0017baa0(void* p, float f);
void fn_00bc66c0(sound_bank* h, void* id, bool on);
}
struct bit8 { XX };
'''
def bits(n,b): return 'struct __attribute__((aligned(8))) %s { char pad_0[%d]; '%('flags_%d'%n,n)+(f'unsigned long long p : {b}; ' if b else '')+'unsigned int on : 1; '+(f'unsigned long long q : {63-b}; ' if b<63 else '')+'};\n'
def F1(pre,args,X,body,helper=''):
    """pre: guard, args: statements between the name and the lookup"""
    out=[]
    for g in ('g_resources->','g_res.set->')[:1]:
        b=pre+args[0]+'    const char* s = fn_0003faac(v);\n'+args[1]+f'    named_object* o = {g}{X}.get(hash(s));\n'+body
        out.append(helper+'extern "C" int F(script_value* v%s) {\n'%(', int n' if 'n ' in pre else '')+b+'}')
    return out
def put(a,*L):
    E[a]=['extern "C" {\n'+XT+'void fn_0017baa0(void* p, float f);\nvoid fn_00bc66c0(sound_bank* h, void* id, bool on);\n}\n'+ST.replace('extern "C" ','')+x for l in L for x in l]
AV='    script_value* a = v + 1;\n'; K='    int k = fn_0003f9e4(a);\n'; K1='    int k = fn_0003f9e4(v + 1);\n'
N2='    if (n != 2) return 0;\n'; R1='    return 1;\n'; R0='    return 0;\n'
put('004fe84c',F1('',(AV,K),'a','    if (o != 0) o->f_8c = k;\n'+R1))
put('0050818c',F1('    if (n != 5) return 0;\n',('',''),'a','    if (o != 0) fn_004f05ac(v + 1, 5, o, 3);\n'+R1),F1('    if (n != 5) return 0;\n',('',''),'a','    if (o != 0) fn_004f05ac(v + 1, n, o, 3);\n'+R1))
put('004f8400',*[F1('',(AV,'    fn_0003faac(a);\n'),'a',x,hp) for hp in ('static inline bool missing(void* p) { return p == 0; }\n',) for x in ('    if (o == 0) return 0;\n    return !missing(fn_00bc3e60(o, &g_type_a, &g_type_c, 0));\n','    void* p = as_actor(o);\n    return p != 0;\n','    return !missing(as_actor(o));\n','    if (as_actor(o) != 0) return 1;\n    return 0;\n','    if (o == 0) return 0;\n    return fn_00bc3e60(o, &g_type_a, &g_type_c, 0) != 0;\n')])
for a,n,p in (('00502b40',321,'c'),('00503fe0',29,'c')):
    hp='struct eff { char pad_0[%d]; bool on; };\n'%n
    put(a,*[F1('',(AV,K),p,'    eff* e = (eff*)as_effect(o);\n    if (e == 0) return 0;\n    '+x+'\n'+R1,hp) for x in ('e->on = k != 0;','if (k != 0) e->on = 1; else e->on = 0;','e->on = k;','if (k) e->on = true; else e->on = false;')])
put('005062d8',F1('',(AV,'    float f = fn_0003fa18(a);\n'),'a','''    u32 id = o != 0 ? o->f_48 : 0;
    world* w = g_scene->w;
    if (w != 0) {
        void* p = fn_001684d8(w, id);
        if (p != 0) fn_0017baa0(p, f);
    }
'''+R1))
put('00506d68',F1(N2,('',''),'a','    if (o != 0) o->bit_10 = fn_0003f9e4(v + 1) != 0;\n'+R1))
put('005076bc',F1(N2,('',K1),'a','    if (o != 0) o->on = k != 0;\n'+R1))
put('004ff8e8',F1('',(AV,K),'b','    if (o == 0) return 0;\n    fn_00bc66c0(g_scene->f_14, &o->id, k != 0);\n'+R1),F1('',(AV,K),'b','    if (o != 0) {\n        fn_00bc66c0(g_scene->f_14, &o->id, k != 0);\n        return 1;\n    }\n'+R0))
put('004f6190',*[F1('',(AV,K),'a','''    void* p = as_actor(o);
    if (p != 0) {
        shape* q = (shape*)fn_0051387c(p);
        if (q != 0 && q->part != 0) q->part->on = k != 0;
    }
'''+R1,bits(936,33)+'struct shape { char pad_0[52]; flags_936* part; };\n')])
put('004f58a8',F1(N2,('',K1),'a','''    if (o != 0) {
        mesh* m = (mesh*)fn_0016820c(g_scene->w, o->f_48);
        if (m != 0) m->f_2a = k;
    }
'''+R1,'struct mesh { char pad_0[42]; u8 f_2a; };\n'))
put('004f7424',*[F1('',(AV,K),'a','''    void* p = as_actor(o);
    if (p == 0) return 0;
    flags_1240* q = (flags_1240*)fn_0051387c(p);
    if (q != 0) '''+x+'\n'+R1,bits(1240,60)) for x in ('q->on = k != 0;','{ if (k != 0) q->on = 1; else q->on = 0; }','{ if (k == 0) q->on = 0; else q->on = 1; }')])
# plain lookups
o_=__import__('common').Original(); 
E['001bc1ec']=['extern "C" named_object* F(named_cache* c, u32 key) { return c->get(key); }']
for a in ('0004ba5c','0004bc20','0004c184','00201370','00201534'):
    w=_s.unpack('>40I',o_.read(int(a,16),160)); off=next(x&0xffff for x in w if x>>26==41)
    E[a]=['struct holder { char pad_0[%d]; named_cache c; };\nextern "C" named_object* F(holder* h, u32 key) { return h->c.get(key); }'%off]
E['0016820c']=[x for x in ('''struct mesh { u32 f_0[12]; };
struct mesh_set { char pad_0[292]; mesh items[80]; named_cache c; };
extern "C" mesh* F(mesh_set* w, u32 id) {
    if (id == 0) return 0;
    cache_entry* e = w->c.lookup(id);
    if (e == 0) return 0;
    return &w->items[*(u8*)&e->value];
}''','''struct mesh { u32 f_0[12]; };
struct mesh_set { char pad_0[292]; mesh items[80]; named_cache c; };
extern "C" mesh* F(mesh_set* w, u32 id) {
    if (id != 0) {
    cache_entry* e = w->c.lookup(id);
    if (e != 0) return &w->items[*(u8*)&e->value];
    }
    return 0;
}''')]
D.update(E)
def wr():
  for a,l in E.items():
    for i,b in enumerate(l): open(f'build/try/ca/{a}_{i}.cpp','w').write(H+('' if b.startswith(('static','struct','extern')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n')
  json.dump(D,open(S+'bodies.json','w'))
if __name__=='__main__': wr(); print(' '.join(E))
