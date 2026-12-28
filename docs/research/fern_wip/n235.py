import os,re,sys; S=os.environ['S']; exec(open(S+'/n233.py').read().split("W=[]\n")[0])
W=[];nt=[]
k='extern "C" const Pu_X& fn_00bce350'
T1='pf = (const @T*)ps; g_0157f468 = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf);'
assert T1 in N
for t in ('Cc_X','Vb_X','Fc_X'):
 for x in ('g_0157f468 = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps); pf = (const @T*)ps;','pf = (const @T*)ps; g_0157f468 = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps);','pf = (const @T*)ps; g_0157f468 = pf; fn_0102b5c4(ps); fn_00bb0aa8(ps);','pf = (const @T*)ps; g_0157f468 = pf; { Fc_X* m = (Fc_X*)ps; fn_0102b5c4(m); fn_00bb0aa8(m); }','{ Fc_X* m = (Fc_X*)ps; g_0157f468 = m; fn_0102b5c4(m); fn_00bb0aa8(m); } pf = (const @T*)ps;'):
  for y in (0,1):
   n=N.replace(T1,x).replace('@T',t)
   if y: n=n.replace('if (pf != 0) ; else if (ps != 0) pf = (const %s*)ps; else if'%t,'if (pf == 0) { if (ps != 0) pf = (const %s*)ps; else if'%t).replace(' }\n  return','} }\n  return')
   W.append(v.replace(k,n+k).replace(U,'ue_X(*l)')); nt.append((t,x,y))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
print(list(enumerate(nt))[:0])
