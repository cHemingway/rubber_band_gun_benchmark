from design import *
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Sans','font.size':12,'pdf.fonttype':42})
ink='#103247'
blue='#0D716E'
green='#5CE0C7'
bg='#f3f8f7'
gold='#ff8835'
light='#507082'
def label(x,y,t,c=ink,size=13,weight='bold',align='left'):
    ax.text(x,y,t,color=c,weight=weight,ha=align,va='center',fontsize=size)
def arrow(a,b,c=ink):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',color=c,mutation_scale=14,lw=1.6,zorder=10))
def gun():
    ax.fill(*np.array(outer).T,color=blue,ec=ink,lw=1.1)
    for h in inner:ax.fill(*np.array(h).T,color=bg,ec=ink,lw=1.1)
    ax.plot([0,-15.5],[-22,-99.8],color=green,lw=7,solid_capstyle='round',zorder=2)
    ax.plot([0,-15.5],[-22,-99.8],color=ink,lw=1,ls=':',zorder=3)
    ax.plot([-.4,131.65],[1.14,-2.27],color=gold,lw=5.6,solid_capstyle='round')
    ax.set_aspect('equal')
    ax.axis('off')
fig=plt.figure(figsize=(12.5,8.5),facecolor=bg)
ax=fig.add_axes([0,0,1,1])
gun()
ax.set_xlim(-38,150);ax.set_ylim(-110,18)
label(-31,12,'SWIFT',size=21)
label(143,12,'LOADING GUIDE     /     SIDE VIEW',blue,11,align='right')
label(-2,12,'2   Rear catch')
arrow((-1.5,9),(-1.5,0.1))
label(90,7,'1   Front notch')
arrow((116,7),(131,-1.2))
label(55,-28,'3',size=15)
arrow((51,-29),(35,-29))
label(80,-25,'One loop per shot',size=16)
for j,t in enumerate(['Seat the front first. Run one strand','down each side. Draw the loop over','the rear tooth onto the small ledge.']):
    label(80,-31-4.4*j,t,light,12,'normal')
label(24,-60,'Spare bands',size=15)
arrow((21,-60),(-5.8,-60))
for j,t in enumerate(['Wrap lengthwise in the two','recesses on the grip. Leave','the moving arm free.']):
    label(24,-65-4.4*j,t,light,12,'normal')
label(24,-87,'Trigger',size=15)
for j,t in enumerate(['Pull back gently. Release','fully to reset the spring.']):
    label(24,-92-4.4*j,t,light,12,'normal')
ax.add_patch(Rectangle((79,-102),63,50,facecolor=ink,ec='none'))
label(83,-58,'REAR DETAIL',green,11)
label(83,-96,'The ledge lifts the loop over the tooth.',bg,11,'normal')
ax=fig.add_axes([.64,.145,.30,.225])
ax.set_facecolor(ink)
ax.fill(*np.array(outer).T,color='#1da897')
ax.plot([-0.58,131.65],[1.14,-2.27],color=gold,lw=15,solid_capstyle='round')
arrow((-6,-2),(-6,3.8),bg)
label(-9.45,-4.2,'Ledge',bg,11)
label(6.6,3.2,'Tooth',bg,11)
arrow((6.4,3.15),(3.8,3.15),bg)
ax.axis('off');ax.set_xlim(-10,13);ax.set_ylim(-6,6);ax.set_aspect('equal')
fig.savefig('output/Loading.png',dpi=154)
fig.savefig('look.png',dpi=90)
plt.close()
fig=plt.figure(figsize=(210/25.4,297/25.4))
ax=fig.add_axes([0,0,1,1])
ax.axis('off');ax.set_aspect('equal')
ax.set_xlim(0,210);ax.set_ylim(0,297)
label(15,278,'SWIFT    /    Tabletop six',size=16)
label(15,270,'Cut on solid lines. Fold each dashed line into a tent with the rings outside.',light,10,'normal')
label(15,264,'Set up in front of a soft backstop. Count the points on cards you topple.',light,10,'normal')
for i in range(4): ax.plot([15+60*i]*2,[24,256],lw=.75,color=ink)
for j in range(3):ax.plot([15,195],[24+116*j]*2,lw=.75,color=ink)
for j in range(2):
    y=24+116*j
    ax.plot([15,195],[y+58]*2,lw=.95,color=light,dashes=(4,3))
    for i in range(3):
        x=45+60*i
        v=[1,2,3][i]
        for r,c in [(24,blue),(19,'white'),(15.5,blue),(12,'white'),(9,gold)]:
            ax.add_patch(Circle((x,y+29),r,fc=c))
        label(x,y+29,str(v),ink,21,align='center')
        ax.text(x,y+87,f'SWIFT   /   0{v}',rotation=180,color=light,fontsize=10,weight='bold',ha='center',va='center')
fig.savefig('output/Tabletop-six.pdf',metadata={'Title':'Swift • Tabletop six'})
fig.savefig('proof.png',dpi=65)
