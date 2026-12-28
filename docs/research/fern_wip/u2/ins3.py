from ins2 import *
def prof(k,ns=range(0,1021,8),anchor='struct mem_group'):
    R=sweep('00bd4e7c',{k:V[k]},anchor,ns,S+'/bd4e.cpp'); o=[]
    for v,_,n in R:
        if o and o[-1][0]==v: o[-1][2]=n
        else: o.append([v,n,n])
    print([(v,'%d-%d'%(a,b)) for v,a,b in o][:40])
if __name__=='__main__':
    prof('base'); prof('count',range(0,1021,30))
    r=compf('00bd4e7c',7000,V['count'],['-O2']); bat.show('00bd4e7c',r[1],99999)
