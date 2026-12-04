from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from figure_scales import apply_scale, AXIS_RECORDS
import argparse
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'figures/slides')
args=parser.parse_args()
R=ROOT/'data/curves'
A=args.output;A.mkdir(parents=True,exist_ok=True)
P='#57068C';G='#777777';T='#277D8E';O='#A45517'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'axes.titlesize':15,'axes.labelsize':13,'legend.fontsize':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white'})
order=[('Z',.01),('G',.025),('F',.05),('A',.1),('B',.2),('C',.3),('E',.5),('D',1.)]
def data(g,t='open'):return json.loads((R/f'{g}-{t}/data.json').read_text())
def save(fig,name):fig.savefig(A/(name+'.png'),dpi=180,bbox_inches='tight');plt.close(fig)
def line(ax,pts,label,c,ls='-',scale=1):
 x=np.array([p['steps'] for p in pts])/1000;y=np.array([p['mean'] for p in pts])*scale;s=np.array([p['std'] for p in pts])*scale
 ax.plot(x,y,label=label,c=c,lw=2,ls=ls);ax.fill_between(x,y-s,y+s,color=c,alpha=.13)
def hold(d):return [dict(steps=s,mean=float(np.mean(v)),std=float(np.std(v,ddof=1))) for s in sorted({r['steps'] for r in d['evaluation']}) for v in [[r['heldout_return'] for r in d['evaluation'] if r['steps']==s]]]
fig,axs=plt.subplots(1,2,figsize=(12,3.7),layout='constrained',sharey=True)
for ax,t in zip(axs,['close','open']):
 means=[]
 for i,(g,e) in enumerate(order):
  d=data(g,t);v=np.array([r['success_rate']*100 for r in d['evaluation'] if r['steps']==d['endpoint']]);means.append(v.mean())
  ax.scatter(i+np.linspace(-.12,.12,5),v,c='#9A9A9A',s=25,zorder=3,clip_on=False)
  ax.scatter(i,v.mean(),marker='D',c=P,s=55,zorder=5,clip_on=False)
 ax.plot(range(8),means,c=P,lw=1.5,zorder=2)
 ax.set(xticks=range(8),xticklabels=[f'{e:g}' for g,e in order],title=t.capitalize()+' drawer',ylim=(0,100),yticks=range(0,101,20),xlabel='Clipping range ε',xlim=(-.4,7.4));ax.grid(axis='y',alpha=.18)
axs[0].set_ylabel('Official success (%)');save(fig,'final_success')
fig,axs=plt.subplots(1,2,figsize=(12,3.4),layout='constrained',sharey=True)
for ax,t in zip(axs,['close','open']):
 vals=np.array([[round(r['success_rate']*50) for r in sorted(data(g,t)['evaluation'],key=lambda r:r['seed']) if r['steps']==data(g,t)['endpoint']] for g,e in order]).T
 ax.imshow(vals,vmin=0,vmax=50,cmap='Purples',aspect='auto')
 for row in range(5):
  for col in range(8):ax.text(col,row,str(vals[row,col]),ha='center',va='center',fontsize=15,color='white' if vals[row,col]>=32 else '#14283D')
 ax.set(xticks=range(8),xticklabels=[f'{e:g}' for g,e in order],yticks=range(5),yticklabels=range(2201,2206),title=t.capitalize()+' drawer · successes / 50',xlabel='Clipping range ε');ax.tick_params(length=0,labelsize=12)
 if t=='open':
  ax.add_patch(Rectangle((.5,3.5),1,1,fill=False,edgecolor=O,lw=3,clip_on=False))
  ax.add_patch(Rectangle((1.5,-.5),1,5,fill=False,edgecolor=T,lw=3,clip_on=False))
 for sp in ax.spines.values():sp.set_visible(False)
axs[0].set_ylabel('Training seed');save(fig,'seed_reliability')
fig,axs=plt.subplots(1,2,figsize=(12,3.65),layout='constrained',sharey=True)
for ax,g in zip(axs,['Z','G']):
 d=data(g);line(ax,d['curves']['training_return'],'Training rollouts — 30-start pool',P);line(ax,d['curves']['evaluation_return'],'Evaluation — all 50 starts',O,'--');line(ax,hold(d),'Held-out evaluation — 20 starts',T,':')
 ax.set(title=f"ε = {d['clip']}",xlabel='Environment steps (thousands)',xlim=(0,786.432));ax.grid(alpha=.18)
for i,ax in enumerate(axs):apply_scale(ax,'return',tag=f'slides/smallest_rewards/{i}')
fig.legend(*axs[0].get_legend_handles_labels(),loc='outside upper center',ncol=3,fontsize=10,frameon=False)
axs[0].set_ylabel('Mean episode return');save(fig,'smallest_rewards')
fig,axs=plt.subplots(1,2,figsize=(12,3.65),layout='constrained')
for g,c in [('Z',G),('G',P)]:
 d=data(g)
 for ax,k in zip(axs,['approx_kl','clip_fraction']):line(ax,d['curves'][k],f"ε = {d['clip']}",c,scale=100 if k=='clip_fraction' else 1)
for ax,title in zip(axs,['Approximate KL','Clip fraction (%)']):ax.set(title=title,xlabel='Environment steps (thousands)',xlim=(0,786.432));ax.legend(ncol=2);ax.grid(alpha=.18)
for ax,k in zip(axs,['approx_kl','clip_fraction']):apply_scale(ax,k,groups=('Z','G'),tag=f'slides/diagnostics/{k}')
save(fig,'diagnostics')
# Analytic single-sample PPO objective: illustrative A=+/-1 and epsilon=.2.
x=np.linspace(.4,1.6,401);eps=.2
fig,axs=plt.subplots(1,2,figsize=(12,3),layout='constrained')
for ax,adv in zip(axs,[1,-1]):
 raw=x*adv;y=np.minimum(raw,np.clip(x,1-eps,1+eps)*adv);boundary=1+eps if adv>0 else 1-eps
 ax.plot(x,raw,c=G,ls='--',lw=1.5,label='Without clipping');ax.plot(x,y,c=P,lw=3,label='PPO clipped objective')
 ax.axvline(boundary,c=O,ls=':',lw=1.5)
 ax.set(xticks=[.4,.8,1,1.2,1.6],xticklabels=['0.4','1 − ε','1','1 + ε','1.6'],xlabel='Policy likelihood ratio ρ',ylabel='Objective contribution',title='A > 0: better than expected' if adv>0 else 'A < 0: worse than expected',xlim=(.4,1.6))
 ax.annotate('No further gain',xy=(1.4,1.2) if adv>0 else (.55,-.8),xytext=(.85,1.5) if adv>0 else (.65,-.48),arrowprops={'arrowstyle':'->','color':O},fontsize=12,color=O)
 ax.grid(alpha=.15)
axs[0].legend(loc='lower right',fontsize=10);save(fig,'ppo_clipping')
# Exactly four recorded checkpoints; faint lines retain all seed trajectories.
fig,ax=plt.subplots(figsize=(12,4),layout='constrained')
for g,c in [('F',P),('E',T)]:
 d=data(g);steps=sorted({r['steps'] for r in d['evaluation']});mat=np.array([[100*next(r['success_rate'] for r in d['evaluation'] if r['steps']==st and r['seed']==seed) for st in steps] for seed in range(2201,2206)]);xs=np.array(steps)/1000
 for row in mat:ax.plot(xs,row,c=c,lw=1,alpha=.22,marker='.',clip_on=False)
 ax.plot(xs,mat.mean(axis=0),c=c,lw=2.5,marker='D',label=f"ε = {d['clip']}",clip_on=False)
 ax.annotate(f"{mat.mean(axis=0)[-1]:.1f}%",(xs[-1],mat.mean(axis=0)[-1]),xytext=(-12,-18),textcoords='offset points',ha='right',color=c,weight='bold')
ax.set(xlabel='Environment steps (thousands)',ylabel='Official success (%)',ylim=(0,100),xticks=xs,xticklabels=[f'{s:,.0f}' for s in xs],title='Opening · four measured checkpoints');ax.legend();ax.grid(alpha=.18);apply_scale(ax,'success',tag='slides/budget_ranking');save(fig,'budget_ranking')
for g,e in order:
 fig,axs=plt.subplots(3,2,figsize=(12,5.5),sharex='col',layout='constrained')
 for col,t in enumerate(['close','open']):
  d=data(g,t)
  for row,k in enumerate(['reward','approx_kl','clip_fraction']):
   ax=axs[row,col]
   if row==0:
    line(ax,d['curves']['training_return'],'Training · 30-start pool',P);line(ax,d['curves']['evaluation_return'],'Evaluation · all 50',O,'--');line(ax,hold(d),'Held-out subset · 20',T,':');ax.set_title(t.capitalize(),fontsize=12)
   else:line(ax,d['curves'][k],'',P,scale=100 if row==2 else 1)
   ax.set_ylabel(['Return','Approx. KL','Clip (%)'][row],fontsize=11);ax.tick_params(labelsize=10);ax.grid(alpha=.18);apply_scale(ax,k,task=t,groups=(g,),tag=f'slides/config_{g}/{t}/{k}')
  axs[2,col].set_xlabel('Environment steps (thousands)',fontsize=11)
 fig.legend(*axs[0,0].get_legend_handles_labels(),loc='outside upper center',ncol=3,fontsize=9,frameon=False)
 save(fig,'config_'+g.lower())
(A/'axis_records.json').write_text(json.dumps(AXIS_RECORDS,indent=2)+'\n')
print('Shared-scale slide charts generated; source experiment data unchanged.')
