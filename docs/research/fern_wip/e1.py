S='/tmp/claude-0/s/551377546439/scratchpad/'
t=open(S+'p27.py').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp("""for i in range(4)]""","""for i in range(PN)]""")
rp("def tws(b):","PN=60\nimport itertools\nPQ=[q for q in itertools.permutations('yePtT') if q.index('y')<q.index('e')]\ndef tws(b):")
rp(r"(\d)(\d)",r"(\d)(\d+)")
i=t.index("    x=['%s %s %s %s %s'%q"); j=t.index("\n",i)
t=t[:i]+"    x=' '.join({'y':y,'e':e,'P':p,'t':tm,'T':to}[c] for c in PQ[v])"+t[j:]
rp("for c in ('; p.set(x, y, z);','(x, y, z);')])\nE['004f901c']","for c in ('; p.set(x, y, z);','(x, y, z);','; p.set(x, y, z);//D')])\nE['004f901c']")
rp("E['004f901c']=[x.replace('g_resources->','g_res.set->')","E['004f901c']=[(x.replace('vecq p;','vecq d, p;').replace('vecq d; d.set','d.set') if '//D' in x else x).replace('g_resources->','g_res.set->')")
rp("'__builtin_altivec_stvx((vector signed int)d.v, 0, m + 320);')","'((spot*)m)->pos = d.v;')")
rp("'struct group { char pad_0[136]; u8 kind; };","'struct spot { char pad_0[320]; simd pos; };\\nstruct group { char pad_0[136]; u8 kind; };")
rp("float f_124; u32 f_128; u8 f_12c; char pad_12d[3];","union { struct { float f_124; u32 f_128; u8 f_12c; }; u32 f_124v[3]; };")
rp("    fn_00518a40(g_res.set->e.get(hash(s)));\n    return 1;\n}''']])","    '''+x+'''\n    return 1;\n}'''] for x in ('fn_00518a40(g_res.set->e.get(hash(s)));','named_cache* c = &g_res.set->e; fn_00518a40(c->get(hash(s)));','named_cache& c = g_res.set->e; fn_00518a40(c.get(hash(s)));','named_object* q = g_res.set->e.get(hash(s)); fn_00518a40(q);')])")
rp("('attach m(0);','attach m(0, 0);')","('attach m(0);','attach m(0, 0);','attach m; m.id = 0; m.all = 0;','attach m; m.all = 0; m.id = 0;','attach m; m.all = m.id = 0;')")
rp("u32 fn_00331de4(void* q); void fn_00517068(void* p, u32 x);","void* fn_00331de4(void* q); void fn_00517068(void* p, void* x);"); rp("u32 x = fn_00331de4(q);","void* x = fn_00331de4(q);")
open(S+'p27.py','w').write(t)
