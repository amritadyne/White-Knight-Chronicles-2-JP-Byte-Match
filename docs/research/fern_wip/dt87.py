from dt86 import *
if __name__=='__main__':
  a='005bcc04'; s=rd(S+'/k1.cpp'); it=[]
  T0='struct T { char p[8]; void* a; u16 b; };'; assert T0 in s
  c0='X x = fn_00563dcc(t->a, t->b);'; e0='fn_0055e700(t->a, G3);'
  for i,(T,c,e) in enumerate(((T0,'X x = fn_00563dcc(t->a, t->b);',e0),
    ('struct Id { void* a; u16 b; X get() const; };\nstruct T { char p[8]; Id i; };','X x = t->i.get();','fn_0055e700(t->i.a, G3);'),
    ('struct Id { void* a; u16 b; X get() const; };\nstruct T { char p[8]; Id i; };','X x = t->i.get();','fn_0055e700(t->i.g(), G3);'),
    ('struct Id { void* a; u16 b; };\nstruct T { char p[8]; Id i; };','Id* i = &t->i; X x = fn_00563dcc(i->a, i->b);','fn_0055e700(i->a, G3);'),
    ('struct Id { void* a; u16 b; };\nstruct T { char p[8]; Id i; };','Id i = t->i; X x = fn_00563dcc(i.a, i.b);','fn_0055e700(t->i.a, G3);'),
    ('struct T { char p[8]; void* a; u16 b; void* ga() { return a; } u16 gb() { return b; } };','X x = fn_00563dcc(t->ga(), t->gb());','fn_0055e700(t->ga(), G3);'),
    ('struct T { char p[8]; void* a; u16 b; };','T* volatile* q = 0; X x = fn_00563dcc(t->a, t->b);',e0),
    ('struct T { char p[8]; volatile u32 a; u16 b; };',c0.replace('t->a','(void*)t->a'),e0.replace('t->a','(void*)t->a')))):
   for w in (0,1,2):
    t=s.replace(T0,T.replace('get() const; };','get() const { return fn_00563dcc(a, b); } void* g() const { return a; } };') if 0 else T).replace(c0,c).replace(e0,e)
    if 'Id { void* a; u16 b; X get' in T:
      p=t.index('struct Id'); q=t.index('extern "C" { X fn_00563dcc'); l=t.index('\n',q)+1
      t=t[:p]+t[t.index('\n',t.index('struct T {'))+1:l]+T.replace('X get() const;','X get() const { return fn_00563dcc(a, b); } void* g() const { return a; }')+'\n'+t[l:]
      if t.count('struct T {')!=1: pass
    if w==1: t=t.replace('extern "C" void fn_005bcc04(T* t) {','struct Tm : T { void go(); };\nvoid Tm::go() { Tm* t = this;').replace('// as .fn_005bcc04','// as ._ZN2Tm2goEv')
    if w==2: t=t.replace('fn_0055b318(&x) && fn_005598f0(&x)','x_.ok()').replace('extern "C" void fn_005bcc04(T* t) {','struct Xk { X x; Xk(X y); };\nextern "C" void fn_005bcc04(T* t) {').replace('x_.ok()','fn_0055b318(&x) && fn_005598f0(&x)')
    it.append((f'{i}{w}',t))
  r=sweep(a,it,4); show(a,r[0][2],16)
