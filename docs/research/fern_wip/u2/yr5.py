from alt import *
s=src('00ae07d8'); V=[]
for d in ('extern const u16 g_0141c664_[];','extern const u16* g_0141c664_;'):
  if d in s:
    V.append(s.replace(d,'').replace('\nvoid f(','\nextern "C" { u16 g_0141c664_[] = { 1, 2, 3, 0xffff }; }\nvoid f('))
    V.append(s.replace(d,'').replace('\nvoid f(','\nextern "C" { extern const u16 g_0141c664_[]; const u16 g_0141c664_[] = { 1, 2, 3, 0xffff }; }\nvoid f('))
    V.append(s.replace(d,'').replace('\nvoid f(','\nextern "C" { extern const u16 g_0141c664_[8]; }\nvoid f('))
run('00ae07d8',V,500)
s=src('00adfa50'); L=[]
Z=lambda v:'o->b = %s; o->a[0] = %s; o->a[1] = %s; o->a[2] = %s; o->a[3] = %s; o->a[4] = %s; o->a[5] = %s; o->a[6] = %s; o->a[7] = %s;'.replace('%s',v)
C=''.join('o->a[%d] = m->a[%d]; '%(i,i) for i in range(8))+'o->b = m->b;'
C2='*o = *m;'
for w in ('__builtin_expect(t < 0, 0) || __builtin_expect(t == 0, 0)','__builtin_expect(t < 0 || t == 0, 0)','__builtin_expect(t <= 0, 0)'):
 for k in (C,C2):
  for ok in ('bool ok = m != 0;','int ok = m != 0;'):
   L.append('int f(s64 t, Tm* o) { if (%s) { %s return 0; } s64 s = (u64)t / 1000000000; const Tm* m = fn_00bcdcc0(&s); %s if (__builtin_expect(ok, 1)) { %s } else { %s } return ok; }'%(w,Z('0'),ok,k,Z('0')))
run('00adfa50',bodies('00adfa50',L),900)
