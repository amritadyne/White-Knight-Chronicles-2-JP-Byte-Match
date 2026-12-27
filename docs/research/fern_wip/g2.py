from g1 import tr
G='/home/user/land/src/game/'
k=open(G+'hkpConstraintConstructionKit.cpp').read(); i=k.index('extern "C" {\nint fn_00e719d8')
H=k[:i]+'extern "C" {\n'
tr('00e71f80',H+'int fn_00e71f80(Kit* t, const hkVector4& v, int k) { t->s->commands.pushBack(5); t->s->commands.pushBack(k); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->lin[k] = 1; t->ang[k] = 1; return i; }\n}\n')
q='int fn_%s(Kit* t, u8 b, float f, float g) { t->s->commands.pushBack(%d); t->s->commands.pushBack(b); hkVector4 q(f, g, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q); t->s->add(%s); return i; }\n}\n'
r=q.replace(', float g','').replace('f, g','f, 0.0f')
tr('00e7348c',H+q%('00e7348c',17,'48, 1, 1'))
tr('00e73644',H+q%('00e73644',16,'64, 1, 1'))
tr('00e7281c',H+r%('00e7281c',21,'64, 1, 2'))
tr('00e729c8',H+r%('00e729c8',20,'48, 1, 2'))
x=open(G+'hkpCharacterProxy_phantomRemoved.cpp').read()
y=x.replace('fn_00ef6640(','fn_00ef67e8(').replace('int z[29]','int z[29]').replace('type == 2','type == 1').replace('+ 12)','+ 8)').replace('hkArray<void*> bodies; int y[3]; hkArray<hkpPhantom*> phantoms;','int y0[3]; hkArray<hkpPhantom*> phantoms;').replace('fn_00e017d0','fn_00df3ff4')
for a in ['hkGetPhantom(m[i].bodyB) == p','p == hkGetPhantom(m[i].bodyB)']:
  for ix in ['d[i] = d[n]; }','T* q = d + n; d[i] = *q; }','T* e = d; e[i] = e[n]; }','T& a = d[i]; a = d[n]; }']:
    tr('00ef67e8',y.replace('hkGetPhantom(m[i].bodyB) == p',a).replace('d[i] = d[n]; }',ix))
