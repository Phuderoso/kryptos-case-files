# Post hoc (not in PREREG262; descriptive): case 240 stored null, P(T1 >= K4's T1 | load_w2 == 11) and | load_w2 >= 11, per stratum
import os, numpy as np
st=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data','cycle262','support','null255.npz')); TK=6.202094781
for s in ['S1','S2','S3','S4','S5','S6']:
    T=st[s][:,0].astype(float); H=st[s][:,3].astype(int); H1=st[s][:,2].astype(int); H0=st[s][:,1].astype(int)
    e=H==11; g=H>=11; ee=e&(H1==5)&(H0==2)
    print(f"{s}: load==11 n {e.sum()} p {np.mean(T[e]>=TK-1e-6) if e.sum() else float('nan'):.3f}; load>=11 n {g.sum()} p {np.mean(T[g]>=TK-1e-6):.3f}; load profile (2,5,11) n {ee.sum()} p {np.mean(T[ee]>=TK-1e-6) if ee.sum() else float('nan'):.3f}")
