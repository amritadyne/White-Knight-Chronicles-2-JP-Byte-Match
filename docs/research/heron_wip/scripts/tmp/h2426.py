import sys,re
exec(open('/tmp/claude-0/nm.py').read())
k=sys.argv[1]
def UK(a):
  t=open('build/heron/uk/%s.cpp'%a).read(); return t[t.index('#include'):].replace('fn_'+a,'fn_@A')
if k=='0':
  t=UK('003f733c').replace('u32 b : 28; u32 a : 1; u32 c : 3; u32 z;','u32 a, z;').replace('e->a = 0;','e->a &= ~8;')
  W('003f733c',t.replace('u16 k = t->n; if (!k) return; u32 n = k; for (u16 i = 0; i < n; i++, e++)','@@1'),flags='-O2',alts=[('@@1',['u16 n = t->n; for (u16 i = 0; i < n; i++, e++)','for (u16 i = 0; i < t->n; i++, e++)','u16 k = t->n; if (!k) return; u32 n = k; for (u16 i = 0; i < n; i++, e++)','u32 n = t->n; for (u16 i = 0; i < n; i++, e++)'])],mx=99)
if k=='1':
  t=UK('00352494').replace('9 : -7','9 : 0'); W('00352494',t,flags='-O2',alts=[],mx=99)
if k=='2':
  t=UK('0021885c'); t=t.replace('u64 h:32; u64 i:1; u64 j:2; u64 k:1; u64 l:28;','union { u64 w; struct { u64 h:32; u64 i:1; u64 j:2; u64 k:1; u64 l:28; }; };')
  i=t.index('s->id = fn_000357a8'); t=t[:i]+'@@1'+t[t.index('if (s->st != 2)'):]
  import itertools
  A='s->id = fn_000357a8(255); s->b = 20; @@k s->c = 0; s->d = 0; s->e = 0; stub_00218474(s); @@i s->f = 0.1f; s->g = 0; s->h = 0; s->a = 0; @@j '
  W('0021885c',t,flags='-O2',alts=[('@@1',[A,A.replace('s->g = 0; s->h = 0; s->a = 0;','s->g = 0; s->a = 0; s->h = 0;'),A.replace('s->g = 0; s->h = 0; s->a = 0;','s->a = 0; s->g = 0; s->h = 0;'),A.replace('s->g = 0; s->h = 0; s->a = 0;','s->h = 0; s->g = 0; s->a = 0;')]),('@@k',['s->k = 0;','s->w &= ~(1ull << 28);']),('@@i',['s->i = 0;','s->w &= ~(1ull << 31);']),('@@j',['s->w &= ~(3ull << 29);','s->j = 0;'])],mx=99)
if k=='3':
  t=UK('006539dc').replace('s->f = 1;','@@1').replace('u32 f0:3; u32 f:1; u32 f1:28;','union { u32 w; struct { u32 f0:3; u32 f:1; u32 f1:28; }; };')
  W('006539dc',t,flags='-O2',alts=[('@@1',['s->w |= 0x10000000; s->w &= ~0x10000000;'.replace('0x10000000','268435456'),'s->f = 1; s->f = 0;','s->f = 1; s->w &= ~268435456u;','s->w |= 268435456; s->f = 0;','s->w = (s->w | 268435456) & ~268435456u;','*(volatile u32*)&s->w |= 268435456; s->w &= ~268435456u;'])],mx=99)
def R(t,*p):
  for a,b in p:
    if a not in t: print('MISSING',a[:50])
    t=t.replace(a,b)
  return t
import glob
if k=='4x':
  for a in ('000f6964','000f6a00'):
    t=UK(a); 
    import re
    t=t.replace('u32 f:1; u32 g:31;','u32 g0:1; u32 f:1; u32 g:30;')
    W(a,t,flags='-O2',alts=[],mx=9)
if k=='5':
  W('00612d3c',UK('00612d3c').replace('0x80000000u','0x40000000u'),flags='-O2',alts=[],mx=9)
if k=='6':
  t=R(UK('003770f0'),('char p[57]; u8 x:6; FW_ fw1_; u8 y:1;','char p[57]; u8 w;'),('e->fw1_.off(0x80000000u)','e->w &= ~2'),('e->fw1_.v |= 0x80000000u','e->w |= 2'))
  W('003770f0',t,flags='-O2',alts=[],mx=9)
if k=='7':
  t=R(UK('008419e4'),('u64 b0 : 2;','u64 b00 : 1; u64 b01 : 1;'),('s->b0 = 0;','s->b00 = 0; s->b01 = 0;'),('s->k4532 = 0; s->h4534 = 0; if (!fn','@@1 if (!fn'),('s->k4528 = 0; bool','bool'))
  t=R(t,('if (!fn_00829220(&s->k4512, (char*)s + 4524, !ff, k)) { } else { ','@@2 { '))
  W('008419e4',t,flags='-O2',alts=[('@@1',['s->k4528 = 0; s->k4532 = 0; s->h4534 = 0;']),('@@2',['if (fn_00829220(&s->k4512, (char*)s + 4524, !ff, k))','bool rr = !ff; if (fn_00829220(&s->k4512, (char*)s + 4524, rr, k))'])],mx=9)
if k=='8':
  t=R(UK('0086e878'),('switch (g_014a54b8->w->k861152) { case 0: s->b2 = 0; break; case 2: s->b2 = 0; break; }','@@1'))
  W('0086e878',t,flags='-O2',alts=[('@@1',['int st = g_014a54b8->w->k861152; if (st == 2 || st == 0) s->b2 = 0;','if (!rd1()) s->b2 = 0;','if (!rd2()) {} else s->b2 = 0;','if (!rd3()) s->b2 = 0;','if (!rd4()) s->b2 = 0;','int st = g_014a54b8->w->k861152; bool z = st == 0; if (st == 2) s->b2 = 0; else if (z) s->b2 = 0;','int st = g_014a54b8->w->k861152; if (st == 2) s->b2 = 0; else if (st == 0) s->b2 = 0;'])],mx=9)
if k=='9':
  t=R(UK('008c4278'),('u32 a : 1; u32 b : 1; u32 r : 30; };','u32 a : 1; u32 b : 1; u32 r : 30; int g() const { return b; } };'),('bool a : 1; bool b : 1; u32 rr : 30; };','@@1; int g() const { return b; } };'),('if (!s->b)','if (!s->g())'),('if (!o->b)','if (!o->g())'),('if (o->b)','if (o->g())'))
  W('008c4278',t,flags='-O2',alts=[('@@1',['bool a : 1; bool b : 1; u32 rr : 30','u32 a : 1; u32 b : 1; u32 rr : 30'])],mx=9)
if k=='10':
  t=UK('003f818c'); i=t.index('struct R {'); j=t.index('struct K8')
  t=t[:i]+'struct R { char p[144]; u32 w; };\n'+t[j:]; i=t.index('{ R* r = stub'); 
  t=t[:i]+'''{ R* r = stub_003f8090(s, a); if (r) { if (b) r->w |= 2; else r->w &= ~2; if (r->w & 4) r->w &= ~8; if (!(r->w & 8)) { r->w |= 8; if (b && s->k8) s->k8->k204++; } } else { r = stub_003f7fa8(s, a); if (r) { if (a) r->w |= 2; else r->w &= ~2; if (r->w & 4) r->w &= ~4; } } }'''
  W('003f818c',t.replace('&= ~8','&= ~@@2').replace('&= ~4','&= ~@@3'),flags='-O2 @@f'[:3],alts=[('@@2',['4','8']),('@@3',['4'])],mx=9)
if k=='11':
  t=UK('009aca4c'); import re
  t=R(t,('u32 f0 : 10; u32 f1 : 1; u32 z0 : 2; u32 a : 1; u32 z1 : 16; u32 b : 1; u32 c : 1;','u32 w;')); i=t.index('if (n->a)'); j=t.index('} s->on = 1')
  t=t[:i]+'if (n->w & 262144) continue; fn_0098716c(o, n->v, k); @@1 '+t[j:]
  W('009aca4c',t,flags='-O2',alts=[('@@1',['n->w |= 262144; n->w &= ~1048576; if (f) n->w |= 2;','n->w |= 262144; n->w &= ~1048576; if (f != 0) n->w |= 2;','n->w = (n->w | 262144) & ~1048576; if (f) n->w |= 2;'])],mx=9)
if k=='12':
  t=UK('0098325c'); t=R(t,('u32 a:30; u32 f:1; u32 b:1; void on() { f = 1; } void off() { f = 0; }','u32 w; void on() { w |= 2; } void off() { w &= ~2; }'),(' void set(bool v) { f = v; }',''),('if (!r || !r->q) return 0;','@@1'))
  W('0098325c',t,flags='-O2',alts=[('@@1',['if (!r || !r->q) return 0;','if (!r) return 0; if (!r->q) return 0;']),],mx=9)
if k=='13':
  t=UK('000f6964'); t=t.replace('u32 b0:16; u32 b1:3; u32 b2:13;','u32 b0;').replace('u32 f:1; u32 g:31;','u32 f;').replace('u32 z24a; u32 e28, e32, e36;','u32 z24a; @@v u32 e28, e32, e36;')
  t=t.replace('s->b1 = 0; s->f = 0;','@@1')
  for a in ('000f6964','000f6a00'):
    W(a,t,flags='-O2',alts=[('@@v',['','volatile']),('@@1',['s->b0 &= ~57344; s->f &= ~1073741824;','s->f &= ~1073741824; s->b0 &= ~57344;'])],mx=9)
if k=='14':
  t=UK('003770f0'); W('003770f0',t.replace('if (h) e->w &= ~2; else { e->w |= 2;','@@1'),flags='-O2',alts=[('@@1',['if (h) e->w &= ~2; else { e->w |= 2;','if (h != 0) e->off(); else { e->on();','if (h) e->off(); else { e->on();','if (h) e->b = 0; else { e->b = 1;']),('u8 w;',['u8 w; void off() { w &= ~2; } void on() { w |= 2; }','union { u8 w; struct { u8 q:6, b:1, r:1; }; }; void off() { b = 0; } void on() { b = 1; }'])],mx=9)
if k=='15':
  t=UK('009aca4c'); W('009aca4c',t.replace('for (N* n = s->h; n; n = n->nx) { if (n->w & 262144) continue;','@@1').replace('N* nx;','@@2 nx;'),flags='-O2',alts=[('@@1',['for (N* n = s->h; n; n = n->nx) { if (n->w & 262144) continue;','for (N* n = (N*)s->h; n != 0; n = (N*)n->nx) { if (n->w & 262144) continue;','N* n = s->h; if (n) do { if (n->w & 262144) continue;'][:2]),('@@2',['N*','u32','void*'])],mx=9)
if k=='16':
  t=UK('000f6964'); t=t.replace('u32 b0:16; u32 b1:3; u32 b2:13;','@@w').replace('u32 f:1; u32 g:31;','@@v').replace('s->b1 = 0; s->f = 0;','@@1')
  for a in ('000f6964','000f6a00'):
    W(a,t,flags='-O2',alts=[('@@v',['u32 f0:1; u32 f:1; u32 g:30;','volatile u32 f0:1; u32 f:1; u32 g:30;']),('@@w',['u32 b0:16; u32 b1:3; u32 b2:13;','u32 b0:16; u32 b1:1, b11:1, b12:1; u32 b2:13;','union { u32 b; struct { u32 b0:16; u32 b1:3; u32 b2:13; }; };','u32 b0:16; volatile u32 b1:3; u32 b2:13;']),('@@1',['s->b1 = 0; s->f = 0;','s->f = 0; s->b1 = 0;','s->b1 = 0; s->b11 = 0; s->b12 = 0; s->f = 0;','s->f = 0; s->b1 = 0; s->b11 = 0; s->b12 = 0;','s->f = 0; s->b &= ~57344;','s->b &= ~57344; s->f = 0;'])],mx=99)
if k=='17':
  t=UK('009aca4c'); t=t.replace('extern u32** g_009aca4c_0;','struct Gz { u32 p[5]; void* k20; }; extern Gz* g_014fae3c;').replace('(void*)(*g_009aca4c_0)[5]','g_014fae3c->k20')
  W('009aca4c',t,flags='-O2',alts=[],mx=9)
if k=='18':
  t=UK('0098325c'); i=t.index('extern "C" {\nint fn_@A')
  t=t.replace('u32 a:30; u32 f:1; u32 b:1; void on() { f = 1; } void off() { f = 0; } void set(bool v) { f = v; }','u32 w; void on() { w |= 2; } void off() { w &= ~2; }'); i=t.index('extern "C" {\nint fn_@A')
  t=t[:i]+'extern "C" @@r fn_@A(void* s, u32* k, float v, int f) { R* r = stub_00980458(s, *k); @@1 }'
  B1='U* u = &((W*)q->w)->u; if (f) u->off(); else u->on(); ((WW*)q->w)->k = v; return 1;'
  W('0098325c',t,flags='-O2',alts=[('@@r',['int','bool','u32','u8']),('@@1',['if (!r || !r->q) return 0; Q* q = r->q; '+B1,'if (r) { Q* q = r->q; if (q) { '+B1+' } } return 0;','if (!r) return 0; Q* q = r->q; if (!q) return 0; '+B1,'if (r && r->q) { Q* q = r->q; '+B1+' } return 0;','Q* q; if (r && (q = r->q) != 0) { '+B1+' } return 0;','if (r) if (Q* q = r->q) { '+B1+' } return 0;'])],mx=99)
if k=='19':
  t=UK('008c4278')
  t=R(t,('u32 a : 1; u32 b : 1; u32 r : 30; };','@@2; @@g };'),('bool a : 1; bool b : 1; u32 rr : 30; };','@@1; @@g };'),('if (!s->b)','if (!s->g())'),('if (!o->b)','if (!o->g())'),('if (o->b)','if (o->g())'))
  W('008c4278',t,flags='-O2',alts=[('@@1',['bool a : 1; bool b : 1; u32 rr : 30','u32 a : 1; u32 b : 1; u32 rr : 30']),('@@2',['bool a : 1; bool b : 1; u32 rr : 30','u32 a : 1; u32 b : 1; u32 rr : 30']),('@@g',['int g() const { return b; }','bool g() const { return b; }','u32 g() const { return b; }','u8 g() const { return b; }'])],mx=99)
if k=='20':
  t=UK('008419e4'); print(t[-900:])
if k=='21':
  t=UK('000f6964'); t=t.replace('u32 e28, e32, e36;','volatile u32 e28, e32, e36;')
  for a in ('000f6964','000f6a00'):
    W(a,t,flags='-O2',alts=[],mx=9)
