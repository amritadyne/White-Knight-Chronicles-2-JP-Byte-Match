import v4,itertools; from v4 import *
b0=dict(F['00b13c18'])['a']; b1=dict(F['00b13c18'])['as']; F.clear()
o13=dict(v1.F.get('00b13c18',[]))
for n,b in (('a',b0),('s',b1)):
  i=b.index('case 4:'); j=b.index('case 5:'); l=b.index('default:'); e=b.index('} }\n// as' if False else '} }',l)
  P={'x':b[i:j],'y':b[j:l],'d':b[l:e]}
  for p in itertools.permutations('xyd'):
    t=b[:i]+' '.join(P[q] for q in p)+b[e:]
    A_('00b13c18',n+''.join(p),t)
    # member access, not references
    u=t.replace('void* o = h->o; u32& a = h->a; u32& bb = h->b;','').replace('fn_00b20fdc(o, a, bb,','fn_00b20fdc(h->o, h->a, h->b,')
    A_('00b13c18',n+''.join(p)+'m',u)
    A_('00b13c18',n+''.join(p)+'q',u.replace('struct H { void* o; u32 a, b; };','struct In { u32 a, b; };\nstruct H { void* o; In i; void st(u32 k, u32 v) { fn_00b20fdc(o, i.a, i.b, k, v); } };').replace('fn_00b20fdc(h->o, h->a, h->b, k, v)','h->st(k, v)'))
if __name__=='__main__': main()
