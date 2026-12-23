"""Does the tail of a fired band clear everything solid ahead of it? Lines from each firing position to the nose."""
from geo import *
h=np.array([14.,HILL+1.0]); n=np.array([XN-6,YN]); top=lambda x: np.interp(x,[9.5,19.5,33,XN-38,XN-9,XN-1.2],[HILL,HILL,13,12.4,18,18])
xs=np.linspace(20,XN-1,300); line=h[1]+(n[1]-h[1])*(xs-h[0])/(n[0]-h[0]); g=line-np.array([top(x) for x in xs])
i=np.argmax(g<1.0); print('band tail runs free to x=%.0f, meets the ramp at %.1f deg incidence, no step ahead of it; muzzle x=%.0f'%(xs[i],degrees(atan2(5.6,29))+degrees(atan2(h[1]-n[1],n[0]-h[0])),XN))
