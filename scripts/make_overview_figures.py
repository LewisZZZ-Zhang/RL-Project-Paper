"""Draw publication figures from measured results and the implemented PPO architecture.

The teaser uses original rollout frames and CSV means. The architecture uses
verified tensor dimensions; vectors/text remain editable in SVG and sharp in PDF.
"""
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INK = '#18384F'
MUTED = '#5A6F7D'
BLUE = '#287BA3'
ORANGE = '#C76535'
TEAL = '#207C72'
GRAY = '#EDF1F4'
LINE = '#CCD7DF'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 14,
                     'pdf.fonttype': 42, 'svg.fonttype': 'none', 'axes.unicode_minus': False})


def text(ax, x, y, value, size=14, color=INK, weight='normal', ha='center', va='center', **kw):
    """Place typography in the diagram's fixed coordinate system."""
    return ax.text(x, y, value, fontsize=size, color=color, weight=weight,
                   ha=ha, va=va, linespacing=1.4, **kw)


def box(ax, x, y, w, h, fill='white', edge=LINE, radius=.10, lw=1.2):
    """Draw a restrained rounded module box, keeping geometry in vector form."""
    patch = FancyBboxPatch((x, y), w, h,
                          boxstyle=f'round,pad=0,rounding_size={radius}',
                          linewidth=lw, edgecolor=edge, facecolor=fill, zorder=1)
    ax.add_patch(patch)
    return patch


def arrow(ax, start, end, color=MUTED, lw=1.6, style='-|>', **kw):
    """Draw a directional dataflow connection between module boundaries."""
    patch = FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=13,
                            linewidth=lw, color=color, shrinkA=0, shrinkB=0, zorder=3, **kw)
    ax.add_patch(patch)


def save(fig, stem):
    """Export a vector PDF/SVG and a high-resolution PNG preview."""
    for ext in ['pdf', 'svg', 'png']:
        options = {'dpi': 240} if ext == 'png' else {}
        if ext == 'pdf':
            options['metadata'] = {'CreationDate': None}
        fig.savefig(ROOT / 'figures' / f'{stem}.{ext}', facecolor='white', **options)
    plt.close(fig)


def teaser():
    """Summarize the two tasks, controlled design, and five-seed outcome means."""
    fig = plt.figure(figsize=(12.6, 4.5))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set(xlim=(0, 12.6), ylim=(0, 4.5)); ax.axis('off')
    text(ax, .20, 4.22, 'How much should PPO clip?', size=23, weight='bold', ha='left')
    text(ax, 12.38, 4.20, 'VISUAL ROBOT MANIPULATION', size=12, color=MUTED, ha='right')
    ax.plot([.20, 12.38], [3.91, 3.91], color=LINE, lw=1.2)
    for x, title in [(.20, '01  TWO DRAWER TASKS'), (4.28, '02  A CONTROLLED COMPARISON'), (8.40, '03  FINAL SUCCESS')]:
        text(ax, x, 3.64, title, size=13, weight='bold', ha='left')
    for x in [4.03, 8.15]:
        ax.plot([x, x], [.38, 3.43], color=LINE, lw=1.)
    # The source montage already contains both cameras. Display it without retouching.
    for y, label, source in [(2.60, 'CLOSE', 'close-start.png'), (1.15, 'OPEN', 'open-start.png')]:
        image = plt.imread(ROOT / 'figures' / source)
        ax.imshow(image, extent=(.20, 2.88, y-.67, y+.67), aspect='auto', zorder=2)
        text(ax, 3.08, y+.16, label, size=14, weight='bold', ha='left')
        text(ax, 3.08, y-.18, '2 views', size=11, color=MUTED, ha='left')
    text(ax, .20, .28, 'Real LIBERO rollouts  •  separate task policies', size=11, color=MUTED, ha='left')
    box(ax, 4.28, 2.45, 3.60, .84, fill='#F2F6F8')
    text(ax, 6.08, 3.01, 'Frozen ResNet-18 + robot state', size=14, weight='bold')
    text(ax, 6.08, 2.68, 'Actor–critic MLPs  ·  pure PPO', size=13)
    text(ax, 6.08, 2.10, 'Only the clipping range changes*', size=13, color=MUTED)
    for i,(group,eps,col) in enumerate([('Z','0.01','#735797'),('A','0.1',BLUE),('B','0.2',ORANGE),('C','0.3',TEAL),('D','1.0','#994C4C')]):
        x=4.28+i*.73
        box(ax,x,1.14,.66,.72,fill=col,edge=col)
        text(ax,x+.33,1.50,f'{group}\n{eps}',size=10.5,color='white',weight='bold')
    text(ax, 6.08, .78, '2 tasks × 5 clips × 5 seeds = 50 runs', size=13, weight='bold')
    text(ax, 4.28, .28, '*Model, reward and budget fixed within each task.', size=10.5, color=MUTED, ha='left')
    # A compact outcome plot shows measured means; uncertainty is in the result figures.
    chart = fig.add_axes([8.95/12.6, .89/4.5, 3.15/12.6, 2.24/4.5])
    rows = list(csv.DictReader((ROOT / 'data/final_groups.csv').open()))
    for task, color, marker, offset in [('close',BLUE,'o',8),('open',ORANGE,'s',-11)]:
        values=[100*float(next(r for r in rows if r['condition']==f'{g}-{task}')['success_rate_mean']) for g in 'ZABCD']
        chart.plot(range(5), values, color=color, marker=marker, markersize=7, lw=2)
        for x,y in enumerate(values):
            chart.annotate(f'{y:.1f}',(x,y),xytext=(0,offset),textcoords='offset points',ha='center',va='bottom' if offset>0 else 'top',fontsize=9,color=color,weight='bold')
    chart.set(xlim=(-.35,4.35),ylim=(-12,115),xticks=range(5),xticklabels=['Z\n0.01','A\n0.1','B\n0.2','C\n0.3','D\n1.0'],yticks=[0,50,100])
    chart.set_ylabel('Success (%)',fontsize=12,color=MUTED,labelpad=2)
    chart.tick_params(axis='both',labelsize=9,length=0,pad=5,colors=MUTED)
    chart.spines[['top','right','left']].set_visible(False);chart.spines['bottom'].set_color(LINE)
    chart.grid(axis='y',color=LINE,alpha=.6,lw=.7);chart.set_axisbelow(True)
    text(ax, 8.49, 3.30, '● Close', size=12, color=BLUE, ha='left')
    text(ax, 10.23, 3.30, '■ Open', size=12, color=ORANGE, ha='left')
    text(ax, 10.40, .45, 'Means over 5 seeds; 50 trials per seed.', size=11, color=MUTED)
    text(ax, 10.40, .16, 'Full seed variation reported in the paper.', size=10.5, color=MUTED)
    save(fig, 'teaser')


def architecture():
    """Render the exact frozen-encoder, shared-projection, separate-MLP architecture."""
    fig=plt.figure(figsize=(12.6,6.5));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,12.6),ylim=(0,6.5));ax.axis('off')
    text(ax,.20,6.22,'Visual PPO actor–critic',size=22,weight='bold',ha='left')
    text(ax,12.35,6.22,'11.970M total  /  0.794M trainable',size=13,color=MUTED,ha='right')
    ax.plot([.2,12.35],[5.94,5.94],color=LINE,lw=1)
    for x,title in [(1.0,'OBSERVATIONS'),(3.32,'FROZEN ENCODER'),(5.60,'PROJECTIONS'),(7.28,'FUSION'),(9.50,'TRAINABLE HEADS')]:
        text(ax,x,5.65,title,size=10.5,weight='bold',color=MUTED)
    # Inputs and frozen shared visual trunk.
    for y,title in [(4.62,'External camera'),(3.32,'Wrist camera')]:
        box(ax,.20,y,1.60,.75,fill='#F5F8FA')
        text(ax,1.,y+.49,title,size=12,weight='bold')
        text(ax,1.,y+.20,'224 × 224 × 3',size=12)
    box(ax,2.15,3.13,2.34,2.24,fill=GRAY,edge='#ADBCC6')
    text(ax,3.32,5.00,'ResNet-18',size=18,weight='bold')
    text(ax,3.32,4.63,'ImageNet · shared weights',size=11)
    text(ax,3.32,4.22,'512 × 7 × 7',size=15)
    text(ax,3.32,3.88,'2 × 2 average pool',size=13)
    text(ax,3.32,3.50,'2,048 features / view',size=12,weight='bold')
    for y in [4.995,3.695]:arrow(ax,(1.8,y),(2.15,y));arrow(ax,(4.49,y),(4.85,y))
    for y,title in [(4.62,'View 1 projection'),(3.32,'View 2 projection')]:
        box(ax,4.85,y,1.50,.75,fill='#E9F4F1',edge=TEAL)
        text(ax,5.60,y+.54,title,size=10.5,weight='bold',color=TEAL)
        text(ax,5.60,y+.30,'2048 → 128',size=13)
        text(ax,5.60,y+.09,'Tanh',size=10.5,color=MUTED)
    box(ax,6.80,3.13,.96,2.24,fill='#F0F5F8',edge=BLUE)
    text(ax,7.28,4.64,'Concat',size=12,weight='bold')
    text(ax,7.28,4.22,'264',size=22,weight='bold',color=BLUE)
    text(ax,7.28,3.66,'128\n128\n+ 8',size=12)
    for y in [4.995,3.695]:arrow(ax,(6.35,y),(6.80,y))
    box(ax,.20,1.80,4.29,.83,fill='#F5F8FA')
    text(ax,2.34,2.36,'Robot state (8) → running normalization',size=13,weight='bold')
    text(ax,2.34,2.03,'EEF position 3  +  axis-angle 3  +  fingers 2',size=12,color=MUTED)
    ax.plot([4.49,7.28],[2.215,2.215],color=MUTED,lw=1.6)
    arrow(ax,(7.28,2.215),(7.28,3.13))
    text(ax,3.32,2.85,'Encoder + BatchNorm fixed; cached features',size=10.5,color=MUTED)
    # Shared representation splits into independent actor and critic MLPs.
    ax.plot([7.76,8.02],[4.22,4.22],color=MUTED,lw=1.6)
    ax.plot([8.02,8.02],[2.55,4.87],color=MUTED,lw=1.6)
    ax.plot(8.02,4.22,'o',color=MUTED,markersize=4)
    for y,col in [(4.87,ORANGE),(2.55,BLUE)]:arrow(ax,(8.02,y),(8.27,y),color=col)
    box(ax,8.27,4.22,2.48,1.15,fill='#FCF0E9',edge=ORANGE)
    text(ax,9.51,5.07,'ACTOR  ·  0.135M',size=13,weight='bold',color=ORANGE)
    text(ax,9.51,4.71,'264 → 256 → 256 → 7',size=12)
    text(ax,9.51,4.41,'Tanh hidden layers  ·  mean μ',size=11)
    box(ax,8.27,1.96,2.48,1.15,fill='#EDF5FA',edge=BLUE)
    text(ax,9.51,2.81,'CRITIC  ·  0.134M',size=13,weight='bold',color=BLUE)
    text(ax,9.51,2.46,'264 → 256 → 256 → 1',size=12)
    text(ax,9.51,2.15,'Tanh hidden layers',size=11)
    arrow(ax,(10.75,4.87),(11.10,4.87),color=ORANGE)
    arrow(ax,(10.75,2.55),(11.10,2.55),color=BLUE)
    box(ax,11.10,4.22,1.25,1.15,fill='#FCF0E9',edge=ORANGE)
    text(ax,11.72,4.96,'Gaussian',size=13,weight='bold',color=ORANGE)
    text(ax,11.72,4.59,'7-D action',size=12)
    text(ax,11.72,5.69,'log σ ∈ ℝ⁷',size=13,color=ORANGE)
    arrow(ax,(11.72,5.49),(11.72,5.37),color=ORANGE)
    text(ax,11.72,3.86,'ΔEEF (6)\n+ gripper (1)',size=11,color=ORANGE)
    box(ax,11.10,1.96,1.25,1.15,fill='#EDF5FA',edge=BLUE)
    text(ax,11.72,2.69,'V(o)',size=19,weight='bold',color=BLUE)
    text(ax,11.72,2.24,'scalar value',size=11)
    ax.plot([.2,12.35],[1.49,1.49],color=LINE,lw=1)
    text(ax,.20,1.17,'GRADIENTS',size=11,weight='bold',color=TEAL,ha='left')
    text(ax,1.70,1.17,'Actor + critic losses update both view projections (0.525M); ResNet stays frozen (11.177M).',size=12,ha='left')
    text(ax,.20,.73,'PREPROCESS',size=11,weight='bold',color=MUTED,ha='left')
    text(ax,1.70,.73,'Both views: native 256² RGB → rotate 180° → bilinear resize 224² → ImageNet normalization.',size=11.5,ha='left')
    text(ax,.20,.29,'ACTION RULE',size=11,weight='bold',color=MUTED,ha='left')
    text(ax,1.70,.29,'Train: sample Gaussian. Evaluate: use mean. Clip executed commands to [−1, 1].',size=11.5,ha='left')
    save(fig,'actor_critic_architecture')


def main():
    """Build both illustrations and record inputs/output hashes for reproducibility."""
    teaser(); architecture()
    names=['teaser','actor_critic_architecture']
    outputs={f'figures/{n}.{e}':hashlib.sha256((ROOT/'figures'/f'{n}.{e}').read_bytes()).hexdigest() for n in names for e in ['pdf','svg','png']}
    manifest={'generator':'scripts/make_overview_figures.py','source_results':'data/final_groups.csv',
              'source_frames':['figures/close-start.png','figures/open-start.png'],
              'architecture_sources':['sections/method.tex','evidence/implementation_check.json'],
              'teaser_statistic':'Final success mean across five seeds, 50 official initial states per seed; no uncertainty bands in teaser.',
              'training_changes':False,'outputs_sha256':outputs}
    (ROOT/'evidence/overview_figures.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('Created teaser and actor–critic architecture: vector PDF/SVG and 240 dpi PNG.')


if __name__=='__main__':
    main()
