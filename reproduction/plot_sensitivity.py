"""Optional figure; exact path weights before rendering. Requires matplotlib."""
from fractions import Fraction as F
from pathlib import Path
from verify_sleep import summary
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ps=[F(i,300) for i in range(30,301)]
names=['Early bird','Fixed calendar','Threshold alarm','Hindsight oracle']
values={name:[float(summary(p)[name][2]) for p in ps] for name in names}
fig,ax=plt.subplots(figsize=(7.1,3.4))
colors=['#1D2428','#526267','#205B61','#889995']
styles=['--',':','-','-.']
for name,color,ls in zip(names,colors,styles):
    ax.plot([float(p) for p in ps],values[name],c=color,ls=ls,lw=1.5)
# At p=1 multiple curves converge; direct labels use leaders from distinct points.
for name,color,x,xt,yt in [
    ('Early bird',colors[0],.93,.83,26.6),
    ('Fixed calendar',colors[1],.72,.75,22.2),
    ('Threshold alarm',colors[2],.69,.73,15.8),
    ('Hindsight oracle',colors[3],.48,.50,17.4)]:
    y=float(summary(F(str(x)))[name][2])
    ax.annotate(name,xy=(x,y),xytext=(xt,yt),fontsize=9,color=color,
                arrowprops=dict(arrowstyle='-',color=color,lw=.5),ha='left')
ax.axvline(1/3,color='#a6b1af',ls='--',lw=.55)
ax.annotate(r'$p=1/3$',(1/3,31.6),xytext=(1/3+.015,31.6),fontsize=9,color='#526267')
ax.set(xlim=(.1,1.03),ylim=(14.5,33),xlabel='Probability of a usable weekly release',ylabel='Expected bill (hours equivalent)')
ax.set_xticks([.1,.25,.5,.75,1])
ax.spines[['top','right']].set_visible(False)
ax.tick_params(length=3,labelsize=9)
fig.tight_layout(pad=.85)
out=Path(__file__).parent
fig.savefig(out/'sensitivity.pdf')
fig.savefig(out/'sensitivity.png',dpi=200)
