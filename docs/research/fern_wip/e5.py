S='/tmp/claude-0/s/551377546439/scratchpad/'
t=open(S+'p27.py').read()
t=t.replace("E['005008c0']=[x.rep","""
LL=[]
for b in E['001bfb40']:
    b=b.replace('g_statics.key)','key)').replace("if (!g_statics.once) { g_statics.key = fn_000769b4(&g_hasher2, g_name, 0, -1, 0, 0); g_statics.once = true; }",'static u32 key = fn_000769b4(&g_hasher2, g_name, 0, -1, 0, 0);').replace('param* q = (param*)p->c.get(s->id);\\n            if (q != 0) {','cache_entry* e = p->c.lookup(s->id);\\n            if (e != 0) {\\n                param* q = (param*)e->value;')
    LL.append(b)
    c=b.replace('i++, s++) {','i++) {\\n        setting* t = &s[i];').replace('s->','t->')
    LL+=[c,b.replace('i++, s++) {','i++, s++) {\\n        setting& t = *s;').replace('s->f','t.f').replace('s->i','t.i')]
E['001bfb40']=LL
E['005008c0']=[x.rep""",1)
open(S+'p27.py','w').write(t)
