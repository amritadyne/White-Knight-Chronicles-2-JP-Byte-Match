import p6q; from p6q import *
C.clear()
s=PP['00b79ce4'][0][1]
o=s[s.index('static inline void cmd('):s.index('\n',s.index('static inline void cmd('))]
v={'g':'static inline void cmd(Ctx* c, u32 h, u32 v) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } c->cur[0] = h; c->cur[1] = v; c->cur += 2; }',
'h':'static inline void cmd(Ctx* c, u32 h, u32 v) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* p = c->cur; p[0] = h; p[1] = v; c->cur = p + 2; }'}
C['00b79ce4']=[(k,s.replace(o,x).replace('cmd(t->r,','cmd(t->r->c,')) for k,x in v.items()]
C['00b79ce4']+=[(k+'r',t.replace('t->w; cmd(t->r->c, 0x41db0, 0xffff)','{ u32 w = t->w; cmd(t->r->c, 0x41db0, 0xffff); }')) for k,t in C['00b79ce4']]
C['00b79ce4']+=[(k+'z',t.replace('T* t) {','T* t) { ').replace('t->w; cmd(t->r->c, 0x41db0, 0xffff);','Rd* r = t->r; t->w; cmd(r->c, 0x41db0, 0xffff);')) for k,t in C['00b79ce4'][:2]]
s=PP['00fc8ce0'][1][1]
C['00fc8ce0']=[]
RO='struct RO { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO(); };'
for k,(r,h) in enumerate(((RO,'d(0), n(0), cap(0x80000000)'),('struct B0 { virtual ~B0(); };\nstruct RO : B0 { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO(); };','d(0), n(0), cap(0x80000000)'))):
  t=s.replace(RO,r)
  C['00fc8ce0']+=[(str(k),t),(str(k)+'q',t.replace('a = x; b = y;','Hk<void*>& p = a; p = x; Hk<void*>& q = b; q = y;')),(str(k)+'l',t.replace('for (int i = 0; i < a.n; i++) if (a[i]) fn_01057274(a[i]); for (int i = 0; i < b.n; i++) if (b[i]) fn_01057274(b[i]);','ar(a); ar(b);').replace('T::T(','static inline void ar(Hk<void*>& h) { for (int i = 0; i < h.n; i++) if (h[i]) fn_01057274(h[i]); }\nT::T(')),
   (str(k)+'i',t.replace('T(const Hk<void*>& x, const Hk<void*>& y, Sk* k) : s(k) {','T(const Hk<void*>& x, const Hk<void*>& y, Sk* k) : a(), b(), c() { s = k;'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    try: go(a,it,3,75)
    except Exception as e: print(a,'EXC',str(e)[:200])
