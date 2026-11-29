import sys, time, random
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from kryptos_text import K4
SYM = "ABCDEFGHIJKLMNOPQRSTUVWXYZ#"
TRI = [(a,b,c) for a in range(3) for b in range(3) for c in range(3)]
CRIB = {21+i:ch for i,ch in enumerate("EASTNORTHEAST")}; CRIB.update({63+i:ch for i,ch in enumerate("BERLINCLOCK")})
def eqs(ct, crib, p, orient):
    n=len(ct); eq=[]
    for b in range(0,n,p):
        L=min(p,n-b)
        for k in range(L):
            for q in range(3):
                j=3*k+q; ax,pi=j//L,j%L
                if orient==0:
                    if b+pi in crib: eq.append((('B',ct[b+k],q),('A',crib[b+pi],ax)))
                else:
                    if b+k in crib: eq.append((('A',crib[b+k],q),('B',ct[b+pi],ax)))
    return eq
def consistent(ct, crib, p, orient, two=True):
    eq=eqs(ct,crib,p,orient)
    if not two: eq=[(('A',)+a[1:],('A',)+b[1:]) for a,b in eq]
    vid=[0]
    def nv(): vid[0]+=1; return vid[0]
    cubes={c:[[nv() for t in range(27)] for s in range(27)] for c in 'AB'}
    cl=[]
    for c in 'AB':
        X=cubes[c]
        for s in range(27):
            e=CardEnc.equals([X[s][t] for t in range(27)],1,top_id=vid[0],encoding=EncType.seqcounter).clauses; cl+=e; vid[0]=max([vid[0]]+[abs(l) for cc in e for l in cc])
        for t in range(27):
            e=CardEnc.equals([X[s][t] for s in range(27)],1,top_id=vid[0],encoding=EncType.seqcounter).clauses; cl+=e; vid[0]=max([vid[0]]+[abs(l) for cc in e for l in cc])
    D={}
    def dig(c,s,a,v):
        k=(c,s,a,v)
        if k not in D:
            d=nv(); D[k]=d; ts=[cubes[c][SYM.index(s)][t] for t in range(27) if TRI[t][a]==v]
            cl.append([-d]+ts); [cl.append([d,-x]) for x in ts]
        return D[k]
    for x,y in eq:
        for v in range(3):
            a=dig(*x,v); b=dig(*y,v); cl.append([-a,b]); cl.append([a,-b])
    with Cadical153(bootstrap_with=cl) as S: return S.solve()
if __name__=="__main__":
    ct=K4
    if len(sys.argv)>1:
        l=list(K4); random.Random(int(sys.argv[1])).shuffle(l); ct="".join(l)
    t=time.time()
    for o in (0,1):
        r=[p for p in range(1,98) if consistent(ct,CRIB,p,o)]
        print(o,len(r),r,round(time.time()-t,1),flush=True)
