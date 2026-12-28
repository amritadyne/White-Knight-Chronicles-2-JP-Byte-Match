"""stubcls.py ADDR CLASS: renames CLASS to stub_CLASS in $S/qout/hk3_ADDR.cpp and in qsyms.txt, so that its other emitted members count as placeholders"""
import os,re,sys; S=os.environ['S']; a,c=sys.argv[1:3]; f=S+'/qout/hk3_%s.cpp'%a; t=open(f).read(); n='stub_'+c
m='%d%s'%(len(c),c); m2='%d%s'%(len(n),n)
t='\n'.join(re.sub(r'(N|K|P|^)%s(?=[CDE\d])'%m,lambda x:x.group(1)+m2,l) if l.startswith('// as') else re.sub(r'\b%s\b'%c,n,l) for l in t.split('\n')); open(f,'w').write(t)
q=open(S+'/qsyms.txt').read().split('\n'); q=[l.replace('ZN'+m,'ZN'+m2).replace('ZNK'+m,'ZNK'+m2) if 'hk3_%s.cpp'%a in l else l for l in q]; open(S+'/qsyms.txt','w').write('\n'.join(q))
