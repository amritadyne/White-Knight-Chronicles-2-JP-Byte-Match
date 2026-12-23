import w1; from w1 import *
o={k:v for k,v in F['00b18304']}; F.clear()
for n in ('wwabcd1','wfabcd1','wwbacd1','wwcdba1'):
  b=o[n].replace('{ int v[3]; if (fn_00ae4ec4(r, v, 3, x, b)) { o->f8 = v[0]; o->f12 = v[1]; o->f16 = v[2]; } break; }','if (fn_00ae4ec4(r, w3, 3, x, b)) { o->f8 = w3[0]; o->f12 = w3[1]; o->f16 = w3[2]; } break;'); assert 'w3' in b
  A_('00b18304',n+'a',b.replace('u16 k, x, b;','u16 k, x, b; int w3[3];'))
  A_('00b18304',n+'b',b.replace('u16 k, x, b;','int w3[3]; u16 k, x, b;'))
  c=b.replace('u16 k, x, b;','u16 k, x, b; float f1; int i1; int v2[2]; int w3[3]; float v4[4];').replace('float v[4]; ','').replace('int v[2]; ','').replace('float v; ','').replace('int v; ','')
  c=c.replace('r, v, 4','r, v4, 4').replace('r, v, 2','r, v2, 2').replace('ae5020(r, &v,','ae5020(r, &f1,').replace('ae4ec4(r, &v,','ae4ec4(r, &i1,').replace('f44 = v;','f44 = f1;').replace('f48 = v;','f48 = i1;')
  for f,z in (('f20',0),('f24',1),('f28',2),('f32',3)): c=c.replace('%s = v['%f,'%s = v4['%f)
  for f in ('f36','f40'): c=c.replace('%s = v['%f,'%s = v2['%f)
  A_('00b18304',n+'c',c)
if __name__=='__main__': main()
