exec(open(__import__('os').environ['S']+'/n55.py').read().split('for ty in (')[0])
b=s.replace('P* self = this;','P* self = this; long long h = (u32)this;').replace('self->destroy()','((void (*)(long long))((void**)*(void**)self)[3])(h)')
for f in (['-fno-tree-sink'],['-fno-gcse'],['-fno-tree-pre'],['-fno-tree-ter'],[]):
    q=swd.compf('fn_00bde430',1,b,['-O2']+f); print(f,bat.sc(T,q[1]),[i for i,y in enumerate(q[1]) if y.startswith('clrldi') and y.endswith('r3,32')][:2])
D='((void (*)(long long))((void**)*(void**)self)[3])(h)'
V=[]
# loops / flags whose PHI keeps h alive on the early path
V.append(('dowhile',b.replace('while (he() && Pb::init(c)) {','if (he() && Pb::init(c)) {')))
V.append(('or0',b.replace('while (he() && Pb::init(c)) {','while (he() && Pb::init(c) && h) {')))
V.append(('retphi',b.replace('return 0;}','return (int)(h & 0);}')))
V.append(('volat',b.replace('long long h = (u32)this;','volatile int zz; long long h = (u32)this;')))
V.append(('mod',b.replace('long long h = (u32)this;','long long h = (u32)this; long long h0 = h;').replace('return 0;}','h = 0; return 0;}')))
V.append(('neg',b.replace('while (he() && Pb::init(c)) {','while (!(a_ || b_ || c_ || d_ || e_ || g_ || !h) && Pb::init(c)) {')))
V.append(('h0',b.replace('while (he() && Pb::init(c)) {','while (h && !(a_ || b_ || c_ || d_ || e_ || g_) && Pb::init(c)) {')))
V.append(('for',b.replace('while (he() && Pb::init(c)) {','for (; he() && Pb::init(c); h = (u32)this) {')))
V.append(('forinc',b.replace('while (he() && Pb::init(c)) {','for (; he() && Pb::init(c); h++) {')))
V.append(('asm',b.replace('long long h = (u32)this;','long long h; __asm__("" : "=r"(h) : "0"((unsigned long long)(u32)this));')))
V.append(('reg',b.replace('long long h =','register long long h =')))
V.append(('const',b.replace('long long h =','const long long h =')))
V.append(('ref',b.replace('long long h =','const long long& h =')))
V.append(('un',b.replace('long long h = (u32)this;','union { long long h; u32 w[2]; }; h = (u32)this;')))
V.append(('un2',b.replace('long long h = (u32)this;','union { long long h; int w[2]; }; w[0] = 0; w[1] = (int)this;')))
V.append(('st',b.replace('long long h = (u32)this;','struct { long long v; } hs = { (u32)this };').replace(D,D.replace('(h)','(hs.v)'))))
for i,(n,x) in enumerate(V):
    r=g((i+5,(x,n))); print(r[0],r[1],r[3:])
print(swd.ERR[:1])
import difflib
for nm,x in V[:1]+[('b',b)]:
    I=swd.compf('fn_00bde430',1,x,['-O2']+(['-fno-tree-sink'] if nm=='b' else []))[1]
    print('##',nm); print('\n'.join(list(difflib.unified_diff(T,I,n=1,lineterm=''))[2:70]))
