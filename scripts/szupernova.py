"""Pantheon+ szupernova-illesztesek a QSC valtozataira.
Hasznalat: python szupernova.py <Pantheon+_Data/4_DISTANCES_AND_COVAR mappa>
"""
import sys, numpy as np, pandas as pd
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize_scalar
D=sys.argv[1]
df=pd.read_csv(D+'/Pantheon+SH0ES.dat',sep=r'\s+'); N=len(df)
cov=np.loadtxt(D+'/Pantheon+SH0ES_STAT+SYS.cov')[1:].reshape(N,N)
m=(df.zHD>0.01)&(df.IS_CALIBRATOR==0); idx=np.where(m)[0]
z=df.zHD.values[idx]; zh=df.zHEL.values[idx]; mb=df.m_b_corr.values[idx]
Ci=np.linalg.inv(cov[np.ix_(idx,idx)]); one=np.ones(len(z)); zg=np.linspace(0,2.5,20001)
def chi2(dl):
    r=mb-5*np.log10(dl); a=one@Ci@r; b=one@Ci@one; return r@Ci@r-a*a/b
def dl_E(E):
    c=np.concatenate([[0],cumulative_trapezoid(1/E,zg)]); return np.interp(z,zg,c)*(1+zh)
def ts_dl(f):  # Timescape tracker (Wiltshire 2009), Hbar0=1
    t0=(2+f)/3; b=2*(1-f)*(2+f)/(9*f); t=np.geomspace(t0*1e-4,t0,200000)
    zz=2**(4/3)*t**(1/3)*(t+b)/(f**(1/3)*t*(2*t+3*b)**(4/3))-1
    fv=3*f*t/(3*f*t+(1-f)*(2+f)); I=np.concatenate([[0],cumulative_trapezoid(2/((2+fv)*t**(2/3)),t)]); I=I[-1]-I
    dL=(1+zz)**2*t**(2/3)*I; o=np.argsort(zz)
    return np.interp(z,zz[o],dL[o])*(1+zh)/(1+z)  # kulso (1+z) szorzo z_HEL-lel, mint a tobbi modellnel
L=minimize_scalar(lambda Om: chi2(dl_E(np.sqrt(Om*(1+zg)**3+1-Om))),bounds=(0.01,1),method='bounded')
print(f'LCDM: Om={L.x:.3f} chi2={L.fun:.1f}')
T=minimize_scalar(lambda f: chi2(ts_dl(f)),bounds=(0.3,0.95),method='bounded')
print(f'Falak-uregek (Timescape): fv0={T.x:.3f} dchi2={T.fun-L.fun:.1f}')
P=minimize_scalar(lambda p: chi2(dl_E((1+zg)**(1/p))),bounds=(0.3,5),method='bounded')
print(f'Hatvanytorveny l~t^p: p={P.x:.3f} dchi2={P.fun-L.fun:.1f}')
W=lambda Om: chi2(dl_E(np.sqrt(Om*(1+zg)**3+(1-Om)*(1+zg))))  # hatarenergia ~ 1/l (D=2)
Q=minimize_scalar(W,bounds=(0.001,1),method='bounded')
print(f'Kvantumhatarok + anyag (D=2): Om={Q.x:.2f} dchi2={Q.fun-L.fun:.1f}; Om=0.31 rogzitve: dchi2={W(0.31)-L.fun:.1f}')
print(f'Egyenletes l~t: dchi2={chi2(np.log(1+z)*(1+zh))-L.fun:.1f}')
print(f'Csak anyag: dchi2={chi2(dl_E((1+zg)**1.5))-L.fun:.1f}')
