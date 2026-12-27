from gt import *
G='/home/user/land/src/game/'
k=open(G+'hkpConstraintConstructionKit.cpp').read(); i=k.index('extern "C" {\nint fn_00e719d8'); H=k[:i]+'extern "C" {\n'
c='hkVector4(f, g, 0.0f, 0.0f)'
Q=['int i = push(t, %s);'%c,'int i = pushv(t, %s);'%c,'hkVector4 q(f, g, 0.0f, 0.0f); int i = pushv(t, q);','hkVector4 q(f, g, 0.0f, 0.0f); int i = push(t, q);']
for v in ['hkVector4 q(f, g, 0.0f, 0.0f);','hkVector4 q; q.set(f, g, 0.0f, 0.0f);']:
    Q+=[v+' hkArray<hkVector4>& d = t->s->data; int i = d.getSize(); d.pushBack(q);',v+' Scheme* s = t->s; int i = s->data.getSize(); s->data.pushBack(q);','Scheme* s = t->s; '+v+' int i = s->data.getSize(); s->data.pushBack(q);','hkArray<hkVector4>& d = t->s->data; '+v+' int i = d.getSize(); d.pushBack(q);','hkArray<hkVector4>& d = t->s->data; int i = d.getSize(); '+v+' d.pushBack(q);']
CT='hkVector4(float x, float y, float z, float w) { union { float f[4]; vf4 q; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; v = u.q; }'
HS=[H]
for n in ['hkVector4(float x, float y, float z, float w) { v = (vf4){x, y, z, w}; }','hkVector4(float x, float y, float z, float w) { set(x, y, z, w); }','hkVector4(float x, float y, float z, float w) { float* p = (float*)&v; p[0] = x; p[1] = y; p[2] = z; p[3] = w; }']:
    assert CT in H; HS.append(H.replace(CT,n))
q='int fn_%s(Kit* t, u8 b, float f, float g) { t->s->commands.pushBack(%d); t->s->commands.pushBack(b); %s t->s->add(%s); return i; }\n}\n'
r=lambda x:x.replace(', float g','').replace('f, g','f, 0.0f')
V('00e7348c',[h+q%('00e7348c',17,x,'48, 1, 1') for h in HS for x in Q])
V('00e7281c',[h+r(q%('00e7281c',21,x,'64, 1, 2')) for h in HS for x in Q])
x='int fn_00e71f80(Kit* t, const hkVector4& v, int k) { t->s->commands.pushBack(5); t->s->commands.pushBack(k); int i = t->s->data.getSize(); t->s->data.pushBack(v); %s return i; }\n}\n'
V('00e71f80',[H+x%y for y in ['u8* p = t->lin + k; p[0] = 1; p[3] = 1;','u8& a = t->ang[k]; u8& b = t->lin[k]; b = 1; a = 1;','u8& a = t->ang[k]; u8& b = t->lin[k]; a = 1; b = 1;','const int k3 = k + 3; t->lin[k3] = 1; t->lin[k] = 1;','t->lin[k + 3] = 1; t->lin[k] = 1;','t->lin[k] = 1; t->lin[k + 3] = 1;','((u8*)t)[k + 16] = 1; t->ang[k] = 1;','t->ang[k] = 1; ((u8*)t)[k + 16] = 1;']])
