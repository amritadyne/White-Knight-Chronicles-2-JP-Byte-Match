import pickle,os,sys,re
V=pickle.load(open(os.environ['S']+'/lifts.pkl','rb'))
for a in sys.argv[1:]:
    r=V.get(int(a,16)); t=r[1] if r else 'none'
    t=re.sub(r'\((?:int|u32|void\*|u8|u16|unk_\w+\*)\)','',t).replace('    ',' '); t=re.sub(r'\n +(?:int|u32|void\*|u8|float|unk_\S+) \w+;','',t); t=re.sub(rf'_{a}','',t); print(t[:1700])
