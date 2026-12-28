import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n803 import *
B=mk5(1,0,0,itc=IB,f=comp4(inv,ref,tm,ios,en(0)),SN=YS%'R11Io_0104cc04')
C="  if ('0' <= *f && *f <= '9') {\n    if (o == 2)"
i=B.index(C); j=B.index("  } else { f = get_monthname",i); k=B.index('\n',j)+1
body=B[i+len("  if ('0' <= *f && *f <= '9') {\n"):j]; ot=B[j+len('  } else { '):k].strip().rstrip('}').strip()
IFS={'a':"if (!('0' <= *f && *f <= '9')) { %s } else {\n%s  }\n"%(ot,body),'b':"if (*f < '0' || '9' < *f) { %s } else {\n%s  }\n"%(ot,body),'c':"if (!(*f < '0' || '9' < *f)) {\n%s  } else { %s }\n"%(body,ot),'d':"if ('0' <= *f) if (*f <= '9') {\n%s  goto e1; }\n  { %s }\n  e1: ;\n"%(body,ot),'e':"if (*f >= '0' && *f <= '9') {\n%s  } else { %s }\n"%(body,ot),'f':"if ('0' <= *f && '9' >= *f) {\n%s  } else { %s }\n"%(body,ot),
'g':"if (({ const Ii_0104cc04& f2 = f; '0' <= *f2 && *f2 <= '9'; })) {\n%s  } else { %s }\n"%(body,ot),'h':"if (('0' <= *f && *f <= '9') == false) { %s } else {\n%s  }\n"%(ot,body),'i':"bool dg = '0' <= *f && *f <= '9'; if (dg) {\n%s  } else { %s }\n"%(body,ot)}
if __name__=='__main__':
  J=[(B,'0')]+[(B[:i]+'  '+v+B[k:],n) for n,v in IFS.items()]
  r=run(AN,YS%'R11Io_0104cc04',J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_0104cc04.cpp','w').write(J[r[0][2]][0])
