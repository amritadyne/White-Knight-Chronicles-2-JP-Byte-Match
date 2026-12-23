import ch13; from ch13 import *
o=dict(C); base=ch12.o; C.clear()
def pick(x,l): return [s for k,s in o[x] if k==l][0]
m=pick('00b658a4','2r'); body='for (u32 i = 0; i < t->n; i++) a[i] = t->v[i]->v;'
assert body in m, m[-300:]
for x in ('00b658a4','00b65624'):
    C[x]=[]
    for lv in ('2r','8r'):
        s0=pick('00b658a4',lv).replace('00b658a4',x)
        for k,b in enumerate(('d.a = s->v.a; d.b = s->v.b; d.c = s->v.c;','d.c = s->v.c; d.a = s->v.a; d.b = s->v.b;')):
          for h in ('M3& d = a[i]; Nd* s = t->v[i]; ','Nd* s = t->v[i]; M3& d = a[i]; '):
            C[x].append((lv+str(k)+h[0],s0.replace(body,'for (u32 i = 0; i < t->n; i++) { '+h+b+' }')))
            C[x].append((lv+str(k)+h[0]+'t',s0.replace(body,'u32 n = t->n; for (u32 i = 0; i < n; i++) { '+h+b+' }')))
for x in ('00b653c0','00b65b20'):
    C[x]=[]
    for lv in ('0r','1r','2r','3r','6r','8r'):
        s0=pick('00b653c0',lv).replace('00b653c0',x)
        C[x].append((lv,s0))
        for ty in ('u32','int'):
          C[x].append((lv+'d'+ty,re.sub(r'for \(u32 i = 0; i < (t->n|n); i\+\+\) (\S+ = [^;]*;)',lambda q:'for (%s i = 0; i != (%s)%s; i++) { const V4& s = t->v[i]->v; V4& d = a[i]; d = s; }'%(ty,ty,q.group(1)),s0)))
          C[x].append((lv+'e'+ty,re.sub(r'for \(u32 i = 0; i < (t->n|n); i\+\+\) (\S+ = [^;]*;)',lambda q:'for (%s i = 0; i < (%s)%s; i++) { V4& d = a[i]; const V4& s = t->v[i]->v; d.x = s.x; d.y = s.y; d.z = s.z; d.w = s.w; }'%(ty,ty,q.group(1)),s0)))
if __name__=='__main__':
    flags(['-O3'])
    for a in C: go(a,C[a],4,40)
