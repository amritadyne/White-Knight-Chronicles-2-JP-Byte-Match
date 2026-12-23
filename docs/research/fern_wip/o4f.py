import o4e; from o4e import *
OLD=dict(C); C.clear()
for a in ('00ca6ac0','00ca69a0'):
  C[a]=[]
  for l,s in OLD[a]:
    if l not in ('u0N','u0Na'): continue
    i=s.index('T::~T()')
    C[a]+=[('q',s.replace('int ext;','int ext; bool is() const { return ext != 0; }').replace('if (!ext)','if (!is())')),('r',s.replace('int ext;','int ext; bool is() const { return ext == 0; }').replace('if (!ext)','if (is())')),('s',s.replace('if (!ext) delete a;','if (ext == 0) { if (a) delete a; }')),('t',s.replace('if (f[i].n < lim)','if (f[i].ok(lim))').replace('int n; };\nstruct Mem','int n; bool ok(int l) const { return n < l; } };\nstruct Mem')),('u',s.replace('if (cap >= 0)','if (own())').replace('int cap; ~Ob','int cap; bool own() const { return (cap & 0x80000000) == 0; } ~Ob')),('v',s.replace('if (cap >= 0)','if ((cap & 0x80000000) == 0)'))]
    C[a]+=[(k+'q',t.replace('int ext;','int ext; bool is() const { return ext != 0; }').replace('if (!ext)','if (!is())')) for k,t in C[a][3:6]]
s=OLD['00d83a18'][0][1]
h0='if (t->n == 0) { t->o = 0; t->n = 1; t->d = &t->b; return t->d; }'
C['00d83a18']=[(str(i),s.replace(h0,x).replace('return t->d + t->n - 1;',y)) for i,(x,y) in enumerate([(x,y) for x in ('if (t->n == 0) { E* r = &t->b; t->o = 0; t->n = 1; t->d = r; return r; }','if (t->n == 0) { E* r = &t->b; t->d = r; t->n = 1; t->o = 0; return r; }') for y in ('return t->d + t->n - 1;','return (E*)p + t->n - 1;','return &t->d[t->n - 1];')])]
s=OLD['00b2aa10'][0][1]
C['00b2aa10']=[('a',s.replace('const void*, int, int)','const char*, int, int)')),('b',s.replace('t->e[i].b = stub_00b2e4dc(t->a, 128);','E* e = t->e; void* m = stub_00b2e4dc(t->a, 128); e[i].b = m;')),('c',s.replace('E* e; u16 k','E* e; u16 k').replace('extern const char KS[];','extern char KS[];').replace('const void*, int, int)','void*, int, int)')),('d',s.replace('stub_00b2a5f0(E*, void*, u32, int, const void*, int, int)','stub_00b2a5f0(E*, void*, u32, int, u32, int, int)').replace('1, KS,','1, (u32)KS,'))]
s=OLD['00cb9530'][0][1]
C['00cb9530']=[(k,s.replace('if (o[i].k == (u64)-1) continue;',r)) for k,r in (('g','if (!o[i].is()) continue;'),('h','bool b = o[i].k != (u64)-1; if (!b) continue;'))]+[('i',s.replace('{ if (o[i].k == (u64)-1) continue; fn_00cb97f4(t, o[i].k, o[i].v); }','if (o[i].is()) fn_00cb97f4(t, o[i].k, o[i].v);'))]
C['00cb9530']=[(l,s.replace('u64 k, v; };','u64 k, v; bool is() const { return k != (u64)-1; } };')) for l,s in C['00cb9530']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,34)
    except Exception as e: print(a,'EXC',str(e)[:200])
