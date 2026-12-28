from famlib import *
FN='extern "C" int fn_00bd4e7c(cache* s, u32 key, resource_ref* v) {'
def wrap(decl,body,keep='',insret='void'):
    def post(s):
        i=s.index(FN); core=s[i:]; s=s[:i].replace('fn_00bd4e7c','fn_rec')
        c=core.replace(FN,'static inline %s insert(cache* s, u32 key, const resource_ref& v) {'%insret).replace('*v)','v)')
        if insret=='void': c=c.replace('return 0;','return;').replace('return 1;','')
        return s+c+decl+'\nextern "C" '+body+'\n'
    return post
W={
'00055504':wrap('struct owner { u32 f_0, f_4; cache c; char pad[64 - 8 - sizeof(cache)]; u32 next; };\nextern "C" u32 fn_mk(void* p);','u32 fn_00bd4e7c(owner* o) { resource_ref v = fn_mk(&o->f_4); insert(&o->c, o->next, v); return o->next++; }'),
'00053fbc':wrap('struct owner { u32 f_0, f_4; cache c; char pad[64 - 8 - sizeof(cache)]; u32 next; };\nextern "C" u32 fn_mk(void* p, u32 a, u32 b, u32 d);','u32 fn_00bd4e7c(owner* o, u32 a, u32 b) { resource_ref v = fn_mk(&o->f_4, a, b, 0); insert(&o->c, o->next, v); return o->next++; }'),
'00057334':wrap('struct item { char p[48]; u32 id; };\nstruct owner { char p[12]; cache c; char pad[72 - 12 - sizeof(cache)]; bool dirty; };','void fn_00bd4e7c(owner* o, item* x) { insert(&o->c, x->id, (u32)x); o->dirty = true; }'),
'005199a0':wrap('struct item { char p[12]; u32 name; };\nstruct owner { char p[36]; cache c; };\nextern char g_pool;\nextern "C" u32 fn_mk(char* p, u32 a, int b, int c, int d, int e);','void fn_00bd4e7c(owner* o, item* x) { u32 k = fn_mk(&g_pool, x->name, 0, -1, 0, 0); insert(&o->c, k, (u32)x); }')}
ST=[('A','r','nn','A',('y','yy','-'),'-','a','-','-','ref'),('q2','r','nn2','d',('z','yy','-'),'-','a','-','rq','u32'),('A','r','nn2','A',('y','yy','k'),'-','n2','ref','rq','ref'),('b2','m4','nc','e',('y','yy','k'),'-','u','ref','kv','val'),('b1','ia','c3','c',('y','yy','k'),'d','u','-','-','ref')]
if __name__=='__main__':
    sec=float(AA[0])
    for a in AA[1:]: climb(a,W[a],ST,sec)
