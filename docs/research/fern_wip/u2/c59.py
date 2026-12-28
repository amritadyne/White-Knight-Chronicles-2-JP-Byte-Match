import c58; from c58 import *
CNT['m']='u16 count = used.count; u32 m = count;'; CNT['m2']='u32 m = n();'; CNT['m3']='u32 m = used.count;'
def src9(k):
    c_,sg_,t,u,gf,ord_=k
    s=src8(('hlm','-','-',u,sg_,t,'-',gf,'-','-'))
    if s is None: return None
    if c_[0]=='m':
        if s.count('upper(base, key, t, count, pos)')!=1: return None
        s=s.replace('upper(base, key, t, count, pos)','upper(base, key, t, m, pos)').replace('u32 m = count; if','if').replace('return; u32 m = count; t','return; t').replace('u16 count = used.count; u16* t',CNT[c_]+' u16* t')
        if c_!='m': s=s.replace('if (count < pos) return','if (m < pos) return')
    else: s=s.replace('u16 count = used.count; u16* t',CNT[c_]+' u16* t')
    if ord_=='b': s=s.replace(CNT[c_]+' u16* t = indices();','u16* t = indices(); '+CNT[c_])
    return s
AX9=[CNT,SG,TT_,UB_,GF,('a','b')]
if __name__=='__main__':
    G=list(itertools.product(CNT,SG,TT_,('-','s','s2','l1','w1'),GF,('a','b'))); random.Random(3).shuffle(G); print(len(G))
    climb5('00bf5754','00bf5754',src9,AX9,G[:320],20)
