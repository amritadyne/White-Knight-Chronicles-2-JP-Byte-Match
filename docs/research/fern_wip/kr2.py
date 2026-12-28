import os;S=os.environ['S'];t=open(S+'/kr1.py').read()
a=t.index('X=[\n'); b=t.index('Z=[')
nx='''X=[]; Y={}
_d=['int k = 0; int a = 1; int b = 2; ','int k = 0, a = 1; ','int a = 1, k = 0; ','int k = 0, a = 1, b = 2, u_ = 0; ']
_f=['float x = ab(E(v,0)), y = ab(E(v,1)), w = ab(E(v,2)); ','float x = ab(E(v,0)); const float y = ab(E(v,1)); const float w = ab(E(v,2)); ','const float x0 = ab(E(v,0)), y = ab(E(v,1)), w = ab(E(v,2)); float x = x0; ']
_1=['if (x > y) { k = 1; a = 0; x = y; } ','if (x > y) { a = 0; k = 1; x = y; } ','if (y < x) { x = y; k = 1; a = 0; } ']
_2=['if (x > w) b = k; ','if (x > w) { b = k; k = 2; } ','if (w < x) b = k; ','if (x > w) { x = w; b = k; k = 2; } ']
for d in _d:
  for f in _f:
    for o in (0,1):
      for p in _1:
        for q in _2:
          bb='' if 'b = 2' in d else 'int b = 2; '
          X.append((d+f if o==0 else f+d)+p+bb+q); Y[len(X)-1]=('b','a')
'''
t=t[:a]+nx+t[b:]
t=t.replace("AC=['X.at(I)','((UF&)X).f[I]','((float*)&X)[I]']","AC=['X.at(I)','((UF&)X).f[I]']").replace("N=['muls(o, o, vec_splat(isq(hd(o, o)), 0)); ',","N=['muls(o, o, vec_splat(isq(hd(o, o)), 0)); ']#").replace("Z=['","Z=['W o; o.zero(); E(o,A) = E(v,B); E(o,B) = -E(v,A); ',").replace("o.zero(); E(o,B) = E(v,A); E(o,A) = -E(v,B); ',","'W o; o.zero(); E(o,B) = E(v,A); E(o,A) = -E(v,B); ','W o; E(o,A) = E(v,B); o.zero(); E(o,B) = -E(v,A); ']#").replace("body=x+'W o; '+z","body=x+z")
t=t.replace("T=['((UF&)o).i[3] = 0; r = o; ',","T=['((UF&)o).i[3] = 0; r = o; ']#").replace('kr1','kr2')
exec(compile(t,'x','exec'))
