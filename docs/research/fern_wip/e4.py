S='/tmp/claude-0/s/551377546439/scratchpad/'
t=open(S+'p25.py').read()
if 'fn_0051f090(void* m, int id' not in t:
    t=t.replace("int fn_0051f090(void* m, u32 id, float f);","int fn_0051f090(void* m, int id, float f);").replace("u32 f_138; u32 f_13c; };","u32 f_138; int f_13c; };").replace("l->f_13c != (u32)-1","l->f_13c != -1")
open(S+'p25.py','w').write(t)
t=open(S+'p27.py').read()
t=t.replace("E['005008c0']=[x.rep","""
C1='l->cur = fvec3(t->x, t->y, t->z);\\n            l->from = fvec3(t->x, t->y, t->z);'
LL=[]
for b in E['004fc760'][::1]:
    k=b.rfind('extern "C" int F(')
    for d,x in (('static inline fvec3 v3(const lamp& q) { fvec3 r; r.x = q.x; r.y = q.y; r.z = q.z; return r; }','l->cur = v3(*t); l->from = v3(*t);'),
      ('static inline fvec3 v3(const lamp& q) { return fvec3(q.x, q.y, q.z); }','l->cur = v3(*t); l->from = v3(*t);'),
      ('static inline fvec3 v3(const lamp& q) { fvec3 r; r.f[0] = q.p[0]; r.f[1] = q.p[1]; r.f[2] = q.p[2]; return r; }','l->cur = v3(*t); l->from = v3(*t);'),
      ('struct fv4 : fvec3 { fv4(const float* q) { x = q[0]; y = q[1]; z = q[2]; } };','l->cur = fv4(t->p); l->from = fv4(t->p);'),
      ('struct fv4 : fvec3 { fv4(const lamp& q) { x = q.x; y = q.y; z = q.z; } };','l->cur = fv4(*t); l->from = fv4(*t);'),
      ('','fvec3 b, c; c.x = t->x; c.y = t->y; c.z = t->z; l->cur = c; b.x = t->x; b.y = t->y; b.z = t->z; l->from = b;'),
      ('','fvec3 b, c; c.f[0] = t->p[0]; c.f[1] = t->p[1]; c.f[2] = t->p[2]; l->cur = c; b.f[0] = t->p[0]; b.f[1] = t->p[1]; b.f[2] = t->p[2]; l->from = b;')):
        LL.append((b[:k]+d+'\\n'+b[k:]).replace(C1,x))
E['004fc760']+=LL
E['005008c0']=[x.rep""",1)
open(S+'p27.py','w').write(t)
