import ins16; from ins16 import *
X.clear()
T1='t += pos; fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16)); *t = index(e);'
INS={'-':T1,'p':'t = &t[pos]; fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16)); *t = index(e);','l':'t = (u16*)((u32)t + pos * 2); fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16)); *t = index(e);','r':'t = (u16*)(pos * 2 + (u32)t); fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16)); *t = index(e);'}
T2='u16 a = index(first);\n        u16 z = index(e);\n        free.first = a;\n        free.count = n;\n        free.last = z;'
INI={'-':T2,'d':'free.first = index(first);\n free.last = index(e);\n free.count = n;','za':T2.replace('u16 a = index(first);\n        u16 z = index(e);','u16 z = index(e); u16 a = index(first);'),'c':T2.replace('free.count = n;','').replace('u16 a','free.count = n; u16 a')}
assert s6.count(T1)==1 and s6.count(T2)==1
def base(a,z,o): return rp(s6,(F1,A1[a]),(F2,A2[z]),('if (e->key == key) {',OR[o][0]),('if (e->key > key) {',OR[o][1]))
if __name__=='__main__':
    for a,z,o in (('y','yy','-'),('y','y','k'),('-','g','-'),('-','-','-'),('w','y','k')):
        for i in INS:
            for j in INI: X[a,z,o,i,j]=rp(base(a,z,o),(T1,INS[i]),(T2,INI[j]))
    with ThreadPoolExecutor(4) as ex:
        for z in sorted(ex.map(st,X),key=lambda z:(z[0]))[:30]: print(*z)
