from hp1 import *
import itertools
i1=[('TR(int n) : m_8(0), m_12(n) {','TR(int n) { m_8 = 0; m_12 = n;'),('TR(int n) : m_8(0), m_12(n) {','TR(int n) { m_12 = n; m_8 = 0;')]
o1=[(': m_8(0), m_12(0) {','{ '+x) for x in ('m_12 = 0; m_8 = 0;','m_8 = m_12 = 0;','m_8 = 0; m_12 = 0;')]
n1=[('m_16[k] = new TR(n);',x) for x in ('TR* o = new TR(n); m_16[k] = o;','m_16[k] = new TR(n);')]
v1=[('rs(k < c2 ? c2 : k, sizeof(T));','rs(k < c2 ? c2 : k, sizeof(T));'),('{ const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }','{ const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }')]
s1=[('m_16.ss(i.m_32);',x) for x in ('m_16.ss(i.m_32);','const int z = i.m_32; m_16.ss(z);')]
J=[(rp(*c)(t),str(k)) for k,c in enumerate(itertools.product(i1,o1,n1,v1[:1],s1))]
init('00f57a50',t)
if __name__=='__main__':
  ev(J,out='hp/f57'); s=open(S+'/hp/f57.cpp').read(); raw(s,n=1,m=80)
