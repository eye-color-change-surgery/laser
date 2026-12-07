from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
O=Path(__file__).parent; plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.2,'figure.dpi':180})
colors=['#146C78','#A34D3D','#365F9D']
def save(fig,n):
 fig.tight_layout(); fig.savefig(O/f'ssmm-v9-figure-{n}.png',dpi=240,bbox_inches='tight'); plt.close(fig)
# Optical toy: optical density = k*m; not an iris forward model
m=np.linspace(.15,2.2,240); f,ax=plt.subplots(figsize=(7.2,3.7));
for i,D in enumerate([.3,.6,.9]): ax.plot(m,D/m,label=f'D = {D:.1f}',color=colors[i]);
ax.set(xlabel='Relative pigment amount, m',ylabel='Effective optical coefficient, k',ylim=(0,3),title='Optical non-identifiability in a reduced model'); ax.scatter([.5,1.5],[1.2,.4],color=colors[1],zorder=3); ax.annotate('Equal D = 0.6',(.5,1.2),(.72,1.72),arrowprops={'arrowstyle':'->'}); ax.legend(frameon=False); save(f,6)
# Recurrence, same normalized total input, different time distributions
f,ax=plt.subplots(figsize=(7.2,3.7)); t=np.linspace(0,12,1201)
for times,label,c in [([0,1,2,3],'Closely spaced inputs',colors[1]),([0,3,6,9],'Separated inputs',colors[0])]:
 b=sum(np.where(t>=s,np.exp(-.5*np.maximum(t-s,0)),0) for s in times); ax.plot(t,b,label=label,color=c,lw=2)
ax.set(xlabel='Dimensionless time',ylabel='Normalized retained material',title='Identical total input, different transient load'); ax.legend(frameon=False); save(f,7)
# paired readings illustrative, deterministic data
x=np.array([.12,.18,.25,.32,.39,.46,.54,.60,.68,.75,.83,.90]); d=np.array([-.02,.04,.02,.05,.03,.07,.04,.09,.06,.08,.10,.11]); y=x+d; means=(x+y)/2; mu=d.mean(); sd=d.std(ddof=1)
f,ax=plt.subplots(figsize=(7.2,3.7)); ax.scatter(means,d,c=colors[0],s=32); ax.axhline(mu,color=colors[2],label=f'Mean difference = {mu:.3f}'); ax.axhline(mu+1.96*sd,color=colors[1],ls='--',label='Mean ± 1.96 SD'); ax.axhline(mu-1.96*sd,color=colors[1],ls='--'); ax.set(xlabel='Mean of two readings (normalized)',ylabel='Reading B − reading A',title='Agreement is not correlation: illustrative paired readings'); ax.legend(frameon=False,loc='upper left'); save(f,8)
# normalized Goldmann relationship (illustrative), P = V + Q/C
c=np.linspace(.5,2,240); f,ax=plt.subplots(figsize=(7.2,3.7));
for i,v in enumerate([.2,.4,.6]): ax.plot(c,(1-v)*c,color=colors[i],label=f'Downstream pressure V = {v:.1f}')
ax.set(xlabel='Normalized conventional outflow facility, C',ylabel='Normalized net inflow, Q',title='Multiple flow states at the same normalized pressure (P = 1)'); ax.legend(frameon=False); save(f,9)
