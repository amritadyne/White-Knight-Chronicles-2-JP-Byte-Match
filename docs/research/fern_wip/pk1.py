from pb1 import *
import re,random
F.clear()
def kept(a): return '\n'.join(l for l in open(S+'/hkok/%s.cpp'%a).read().split('\n') if not l.startswith('// as') and 'stub_any();' != l[-11:] and '#include' not in l)
H=kept('00ad2f1c'); H=H[:H.index('Op* f(T* t')]
H3=kept('00ad3a70'); H3=H3[:H3.index('Op* f(T* t')]
P0='if (unlikely(unlikely(path == 0) || unlikely(path[0] == 0))) return fail(t, o, 0x80010705);'
a='00ad35b8'
add(a,V(H+'Op* f(T* t, At* at, const char* path) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; @0 @1 @2 return fn_00ad2178(t, o); }',['o->ty = 15; o->st = 1; sn(&o->nm, path);','o->st = 1; o->ty = 15; sn(&o->nm, path);'],[P0,P0.replace('path[0]','*path'),'if (unlikely(path == 0) || unlikely(*path == 0)) return fail(t, o, 0x80010705);'],['if (at && unlikely((at->fl & ~0x880) != 0)) return fail(t, o, 0x80010707);','if (unlikely(bada(at))) return fail(t, o, 0x80010707);']))
F[a]+=[x.replace(H,H3) for x in F[a]]
a='00ad336c'
h=H.replace('u32 z[7]; u32 fl;','u32 z0[2]; s64 pr; s8 pp; u8 zz[7]; u32 z9; u32 fl;',1).replace('const void* a144; u32 z3[3];','u32 a144; u16 a148; u16 z148; u32 z3[2];')+X(a,'void* fn_00ad1df4(T*, u32, const char*)')
st=['o->pp = -128;','o->st = 9;','o->pr = 0x7fffffffffffffffLL;','o->a184 = a;','o->a168 = b;','o->ty = 9;','o->a112 = a;','o->a128 = b;','o->a160 = h;']
random.seed(1); L=[]
for i in range(150):
    s=st[:]
    if i: random.shuffle(s)
    for hh in (h,):
        L.append(hh+'Op* f(T* t, At* at, const char* path, s64 a, s64 b) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; '+P0+' if (unlikely(b < 0)) return fail(t, o, 0x80010707); if (unlikely(a < 0)) return fail(t, o, 0x80010707); if (at) { @A } '.replace('@A','if (at->fl & 0x3000) return fail(t, o, 0x80010707); if (at->fl & 12) return fail(t, o, 0x80010707);')+['u32 m = (o->fl & 0x2000) ? 0x201 : 1; if (o->fl & 0x1000) m |= 0x100;','u32 k = o->fl; u32 m = (k & 0x2000) ? 0x201 : 1; if (k & 0x1000) m |= 0x100;'][i%2]+' void* h = fn_00ad1df4(t, 1, path); if (unlikely(h == 0)) return fail(t, o, 0x8001070a); '+' '.join(s)+' sn(&o->nm, path); '+['o->a148 = m; o->v = nv;','o->v = nv; o->a148 = m;'][i%3>1]+' return fn_00ad2178(t, o); }')
add(a,L)
a='00ad6d08'
K=kept('00ad6ef4'); i=K.index('void f(T* t)'); hd=K[:i].replace('struct M {','struct T; struct Vd { virtual void v0(); virtual void v1(T*, u32, int, int); };\nstruct M {',1)
hd=hd.replace('struct T { u8 z[200];','struct T { virtual void v0(); u8 z[196];').replace('u8 z1[84];','u8 z1[48]; void* md; u8 z3[32];')+AT0 if 0 else hd.replace('struct T { u8 z[200];','struct T { virtual void v0(); u8 z[196];').replace('u8 z1[84];','u8 z1[48]; void* md; u8 z3[32];')
E=open(S+'/hkok/00acf3b0.cpp').read(); AT=E[E.index('#include <ppu_int'):E.index('struct T {')]
b=K[i:]; b=b[:b.rindex('}')]
b=b.replace(' fn_00ad5300(t, 0); fn_00adfe40(&t->m);','').replace('fn_00adfe40(&t->m); __asm__','cas(&gl, (u32)t, 0); fn_00adfe40(&t->m); __asm__').replace('fn_00adfd88(&t->m); double','double')
print(b)
hh=AT+'\n'.join(l for l in hd.split('\n') if 'ad5300' not in l)+'extern volatile u32 gl __asm__("lbl_0153d244");\nextern "C" void fn_00ac9870(void*);\n'+X(a,'Vd* fn_00acf1b0(T*)')
hh=hh.replace('extern "C" void stub_any();','')
for c in ('cas(&gl, (u32)t, 0);','casr(&gl, (u32)t, 0);','(void)casi(&gl, (u32)t, 0);'):
  for e in (' fn_00ac9870(t->md); Vd* v = fn_00acf1b0(t); t->v0(); v->v1(t, 0x10100103, 0, 0); }',' fn_00ac9870(t->md); Vd* v = fn_00acf1b0(t); if (1) { t->v0(); v->v1(t, 0x10100103, 0, 0); } }'):
    add(a,hh+b.replace('cas(&gl, (u32)t, 0);',c)+e)
if __name__=='__main__': run(1300)
