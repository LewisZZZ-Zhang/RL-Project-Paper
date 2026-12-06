"""Evidence plots for the discussion, derived from the original five-seed records."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from figure_scales import apply_scale
ROOT=Path(__file__).resolve().parents[1]
P='#57068C';T='#277D8E';O='#A45517';GREY='#777777'
COL={'Z':GREY,'G':O,'F':P,'E':T,'D':O}
def data(g,t='open'):
 return json.loads((ROOT/'data/curves'/f'{g}-{t}'/'data.json').read_text())
def success(ax,g,task='open',individual=False):
 d=data(g,task);steps=sorted({r['steps'] for r in d['evaluation']});xs=np.array(steps)/1000
 vals=np.array([[next(r['success_rate']*100 for r in d['evaluation'] if r['seed']==seed and r['steps']==s) for s in steps] for seed in range(2201,2206)])
 if individual:
  for v in vals:ax.plot(xs,v,color=COL[g],alpha=.16,lw=.8)
 ax.plot(xs,vals.mean(0),color=COL[g],lw=2,marker='o',markersize=4,label=f"ε = {d['clip']:g}",clip_on=False)
 apply_scale(ax,'success',task=task);ax.set_ylabel('Official success (%)');return vals.mean(0)
def kl(ax,g,groups):
 d=data(g);p=d['curves']['approx_kl'];x=np.array([r['steps'] for r in p])/1000;y=np.array([r['mean'] for r in p]);sd=np.array([r['std'] for r in p])
 ax.plot(x,y,color=COL[g],lw=1.5,label=f"ε = {d['clip']:g}");ax.fill_between(x,y-sd,y+sd,color=COL[g],alpha=.13,linewidth=0)
 apply_scale(ax,'approx_kl',groups=tuple(groups));ax.set_ylabel('Approximate KL')
def finish(fig,axes,name,mode):
 for ax in axes:
  ax.set_xlabel('Environment steps (thousands)');ax.grid(alpha=.18);ax.spines[['top','right']].set_visible(False)
 fig.legend(*axes[0].get_legend_handles_labels(),loc='outside upper center',ncol=3,frameon=False)
 folder=ROOT/'figures'/('slides' if mode=='slides' else 'discussion');folder.mkdir(exist_ok=True)
 for ext in (['png'] if mode=='slides' else ['png','pdf']):fig.savefig(folder/f'{name}.{ext}',dpi=180,bbox_inches='tight',metadata={'CreationDate':None} if ext=='pdf' else None)
 plt.close(fig)
for mode in ['paper','slides']:
 fs=12 if mode=='slides' else 9
 plt.rcParams.update({'font.family':'DejaVu Sans','font.size':fs,'axes.titlesize':fs+1,'axes.labelsize':fs,'legend.fontsize':fs,'pdf.fonttype':42})
 size=(12,3.8) if mode=='slides' else (10.5,3.35)
 fig,axs=plt.subplots(1,2,figsize=size,layout='constrained')
 for ax,task in zip(axs,['close','open']):
  for g in ['F','E']:
   ys=success(ax,g,task,individual=True);x=data(g,task)['endpoint']/1000
   ax.annotate(f'{ys[-1]:.1f}%',(x,ys[-1]),xytext=(-8,-16 if (task=='close' and g=='F') or (task=='open' and g=='E') else 7),textcoords='offset points',ha='right',color=COL[g],fontsize=fs)
  ax.set_title('Closing' if task=='close' else 'Opening')
 finish(fig,axs,'task_learning',mode)
 for name,groups in [('small_updates',['Z','G','F']),('large_updates',['F','D'])]:
  fig,axs=plt.subplots(1,2,figsize=size,layout='constrained')
  for g in groups:success(axs[0],g);kl(axs[1],g,groups)
  if name == 'large_updates':
   # Display the requested 0--10 KL window; retain the original curves and SD bands.
   axs[1].set_ylim(0,10);axs[1].set_yticks(np.arange(0,11,2))
  axs[0].set_title('Opening: evaluation success');axs[1].set_title('Opening: policy-update size')
  finish(fig,axs,name,mode)
 fig,axs=plt.subplots(1,2,figsize=size,layout='constrained')
 for ax,g in zip(axs,['G','F']):
  d=data(g);steps=sorted({r['steps'] for r in d['evaluation']})
  for seed,c in zip(range(2201,2206),['#57068C','#277D8E','#A45517','#777777','#BB5599']):
   ys=[next(r['success_rate']*100 for r in d['evaluation'] if r['seed']==seed and r['steps']==s) for s in steps]
   ax.plot(np.array(steps)/1000,ys,color=c,lw=1.5,marker='.',label=str(seed),clip_on=False)
  apply_scale(ax,'success');ax.set(title=f"Opening: ε = {d['clip']:g}",ylabel='Official success (%)')
 finish(fig,axs,'seed_learning',mode)
evidence={}
for task in ['close','open']:
 for g in ['Z','G','F','E','D']:
  d=data(g,task);steps=sorted({r['steps'] for r in d['evaluation']})
  evidence[f'{g}-{task}']={'clip':d['clip'],'success_checkpoints':[{'steps':s,'mean_percent':float(np.mean([r['success_rate']*100 for r in d['evaluation'] if r['steps']==s]))} for s in steps],'final_kl':d['curves']['approx_kl'][-1]['mean'],'final_clip_fraction':d['curves']['clip_fraction'][-1]['mean'],'final_seed_counts':[round(next(r['success_rate'] for r in d['evaluation'] if r['steps']==d['endpoint'] and r['seed']==seed)*50) for seed in range(2201,2206)]}
(ROOT/'evidence/discussion_evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
print('Generated discussion figures from existing evaluation and PPO diagnostic records.')
