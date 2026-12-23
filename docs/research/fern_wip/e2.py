S='/tmp/claude-0/s/551377546439/scratchpad/'
t=open(S+'p27.py').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp("PN=60\n","PN=(0,10,20,30,40,50)\n"); rp("for i in range(PN)]","for i in PN]")
rp("for a in E: E[a]=[tws(b) for b in E[a]]","""def lam(b):
    r=[b]; s='lamp* t = (lamp*)fn_00525adc(m, l->f_138);'
    if s in b:
        k=b.rfind('extern "C" int F(')
        d='extern "C" lamp* lampp(void*, u32) asm(".fn_00525adc");\\nextern "C" lamp& lampr(void*, u32) asm(".fn_00525adc");\\nextern "C" u32 lampu(void*, u32) asm(".fn_00525adc");\\nstruct lights { lamp* get(u32 id) { return lampp(this, id); } lamp& ref(u32 id) { return *lampp(this, id); } };\\nstatic inline fvec3 color_of(const lamp& t) { return t.color; }\\nstatic inline const fvec3& color_at(void* m, u32 id) { return lampp(m, id)->color; }\\nstruct lamp_h { u32 p; lamp* operator->() const { return (lamp*)p; } };\\n'
        for x in ('lamp* t = lampp(m, l->f_138);','lamp& t = lampr(m, l->f_138);','lamp* t = (lamp*)lampu(m, l->f_138);','u32 t = lampu(m, l->f_138);','lamp* t = ((lights*)m)->get(l->f_138);','lamp& t = ((lights*)m)->ref(l->f_138);','const lamp* t = lampp(m, l->f_138);','lamp_h t = { lampu(m, l->f_138) };','void* t = fn_00525adc(m, l->f_138);','volatile lamp* t = lampp(m, l->f_138);'):
            y=(b[:k]+d+b[k:]).replace(s,x)
            if '& t' in x: y=y.replace('t->','t.')
            if x.startswith(('u32 t','void* t')): y=y.replace('t->','((lamp*)t)->')
            r.append(y)
    return r
for a in E: E[a]=[y for b in E[a] for y in lam(tws(b))]""")
i=t.index("union { struct { float f_124;"); j=t.index("u32 f_124v[3]; };",i)+len("u32 f_124v[3]; };")
t=t[:i]+"FLD"+t[j:]
rp("        '''+z+'''\n    }\n    e->f_11c = p;\n    e->f_124 = (float)(u32)k * 0.03f;\n    e->f_128 = 0;\n    e->f_12c = 1;\n","        '''+z+'''\n    }\n    '''+w+'''\n")
i=t.index("for z in ('p.x += 0.5f - h.x;"); j=t.index("])",i)
t=t[:i]+"for z in ('p.x += 0.5f - h.x; p.y += 0.5f - h.y;',) for w in ('e->f_11c = p; e->f_124 = (float)(u32)k * 0.03f; e->f_128 = 0; e->f_12c = 1;','e->f_12c = 1; e->f_128 = 0; e->f_11c = p; e->f_124 = (float)(u32)k * 0.03f;','e->f_12c = 1; e->f_11c = p; e->f_128 = 0; e->f_124 = (float)(u32)k * 0.03f;')"+t[j:]
rp("\nfor a in E: E[a]=[y for","""
def fl(b):
    if 'FLD' not in b: return [b]
    U_=lambda s,n: 'union { %s; char u%d[4]; };'%(s,n)
    f=['float f_124','u32 f_128','u8 f_12c']
    return [b.replace('FLD',' '.join(U_(x,i) if m>>i&1 else x+(';' if i<2 else '; char pad_12d[3];') for i,x in enumerate(f))) for m in range(8)]
for a in E: E[a]=[z for y in E[a] for z in fl(y)]
for a in E: E[a]=[y for""")
rp("'((spot*)m)->pos = d.v;')","'__builtin_altivec_stvx(__builtin_altivec_lvx(0, (int*)&d), 320, (int*)m);')")
open(S+'p27.py','w').write(t)
