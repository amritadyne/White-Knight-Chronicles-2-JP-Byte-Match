from gt import *
G='/home/user/land/src/game/'
k=open(G+'hkpConstraintConstructionKit.cpp').read(); i=k.index('extern "C" {\nint fn_00e719d8'); H=k[:i]+'extern "C" {\n'
V('00e71f80',[H+'int fn_00e71f80(Kit* t, const hkVector4& v, int k) { t->s->commands.pushBack(5); t->s->commands.pushBack(k); int i = t->s->data.getSize(); t->s->data.pushBack(v); %s return i; }\n}\n'%x for x in ['t->lin[k] = 1; t->ang[k] = 1;','t->ang[k] = 1; t->lin[k] = 1;','t->lin[k] = t->ang[k] = 1;','t->ang[k] = t->lin[k] = 1;']])
Q=['hkVector4 q(f, g, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q);','int i = t->s->data.getSize(); t->s->data.pushBack(hkVector4(f, g, 0.0f, 0.0f));','int i = t->s->data.getSize(); hkVector4 q(f, g, 0.0f, 0.0f); t->s->data.pushBack(q);','hkVector4 q; q.set(f, g, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q);','int i = t->s->data.getSize(); hkVector4 q; q.set(f, g, 0.0f, 0.0f); t->s->data.pushBack(q);']
q='int fn_%s(Kit* t, u8 b, float f, float g) { t->s->commands.pushBack(%d); t->s->commands.pushBack(b); %s t->s->add(%s); return i; }\n}\n'
r=lambda x:x.replace(', float g','').replace('f, g','f, 0.0f')
V('00e7348c',[H+q%('00e7348c',17,x,'48, 1, 1') for x in Q])
V('00e7281c',[H+r(q%('00e7281c',21,x,'64, 1, 2')) for x in Q])
