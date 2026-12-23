"""Force balance. Rubber: stress = G(l - 1/l^2), G ~ 0.45 MPa for common natural-rubber office bands (assumed)."""
from geo import *; from scipy.optimize import brentq
G=.45
def band(L0,w=3.2,t=.8): # flat length L0
    return lambda span: 2*w*t*G*((span/L0)-(L0/span)**2)
def tens(psi,F):
    s=np.array(pol(RR+1.2,psi)); nose=np.array([XN-6,YN]); hill=np.array([9.5,HILL+1])
    direct=s[1]+(nose[1]-s[1])*(hill[0]-s[0])/(nose[0]-s[0])>hill[1] or s[0]>hill[0]
    tgt=nose if direct else hill
    span=np.hypot(*(nose-s)) if direct else np.hypot(*(hill-s))+np.hypot(*(nose-hill))
    u=(tgt-s)/np.hypot(*(tgt-s)); f=F(span); return f,abs(s[0]*u[1]-s[1]*u[0]),span
for nm,L0 in (('#33 (89x3.2)',89),('#32 (76x3.2)',76)):
  F=band(L0)
  for n in (6,1):
    r=[tens(PSI_TR-k*PITCH,F) for k in range(n)]; tot=sum(x[0] for x in r); tq=sum(x[0]*x[1] for x in r)
    ax=tot; mu=.3; tqn=tq-.25*4.0*ax*1.2; Nf=tqn/28.5
    A=np.array(loc(PA,.2,27.8)); rA=A-np.array(P); a=radians(PA); tt=np.array([cos(a),-sin(a)]); oo=np.array([sin(a),cos(a)])
    n_=tt*cos(radians(5.4))+oo*sin(radians(5.4)); arm=rA[0]*n_[1]-rA[1]*n_[0]; f_=np.array([-n_[1],n_[0]]); farm=abs(rA[0]*f_[1]-rA[1]*f_[0])
    fing=24.; pull=(Nf*(arm+mu*farm)+6)/fing
    b=radians(PB); tb=np.array([cos(b),-sin(b)]); ob=np.array([sin(b),cos(b)]); rB=np.array(pol(30,PB))-np.array(P)
    nb=tb*cos(radians(19))+ob*sin(radians(19)); ab=rB[0]*nb[1]-rB[1]*nb[0]; fb=np.array([-nb[1],nb[0]]); fab=abs(rB[0]*fb[1]-rB[1]*fb[0])
    print(nm,n,'bands: F each %.1f N, total %.0f N, wheel torque %.0f Nmm, pallet %.1f N, trigger pull %.1f N (mu .3), %.1f (mu .4); A draw-in arm %.2f'%(r[0][0],tot,tq,Nf,pull,(Nf*(arm+.4*farm)+6)/fing,arm),
      '| B self-return arm %.1f vs friction %.1f -> resets up to mu=%.2f; hold force %.1f N'%(ab,mu*fab,ab/fab,Nf*(ab+mu*fab)/fing), '| spans %.0f..%.0f'%(r[0][2],r[-1][2]))
    if n==6: P6=tot
  # barrel: channel, web 1.0, flanges 1.25 x 7, mid height 13.5
  H,tw,tf,b_=13.0,1.0,1.25,7.0; E=3000
  Aw,Af=(H-2*tf)*tw,tf*b_; At=Aw+2*Af; zc=(Aw*tw/2+2*Af*b_/2)/At
  Iz=Aw*(zc-tw/2)**2+(H-2*tf)*tw**3/12+2*(Af*(b_/2-zc)**2+tf*b_**3/12); Iy=tw*(H-2*tf)**3/12+2*Af*((H-tf)/2)**2
  L=150; Pe=pi**2*E*Iz/L**2; e=14-5; M=P6*e
  print('  barrel: lateral Euler load %.0f N (SF %.1f), bend stress %.1f MPa, nose rise %.1f mm'%(Pe,Pe/P6,M*H/2/Iy+P6/At,M*L**2/2/E/Iy/(1-P6/(pi**2*E*Iy/L**2))))
Lf=np.hypot(LEAF_B[0]-LEAF_A[0],LEAF_B[1]-LEAF_A[1])-8
for d in (1.8,1.8+.171*Lf): print('leaf defl %.1f: force %.2f N, stress %.0f MPa'%(d,3*3000*5*0.9**3/12/Lf**3*d,1.5*3000*0.9*d/Lf**2))
