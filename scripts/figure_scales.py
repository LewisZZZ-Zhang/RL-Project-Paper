"""Task-specific time axes; KL shared within configurations; other Y axes shared globally."""
import json
from pathlib import Path
from functools import lru_cache
from matplotlib.ticker import MaxNLocator
X_LIMITS = {'close': (0., 250.), 'open': (0., 800.)}
X_TICKS = {'close': (0, 50, 100, 150, 200, 250), 'open': (0, 200, 400, 600, 800)}
Y_LIMITS = {'return': (-1., 1.5), 'clip_fraction': (0., 100.), 'success': (0., 100.)}
Y_TICKS = {'return': (-1, -.5, 0, .5, 1, 1.5), 'clip_fraction': (0, 25, 50, 75, 100), 'success': (0, 20, 40, 60, 80, 100)}
AXIS_RECORDS = []

@lru_cache(None)
def kl_scale(groups):
    """Use both tasks and their complete mean +/- SD envelopes, with round ticks."""
    points=[]
    for group in groups:
        for task in ('close','open'):
            p=Path(__file__).resolve().parents[1]/'data/curves'/f'{group}-{task}'/'data.json'
            points.extend(json.loads(p.read_text())['curves']['approx_kl'])
    lo=min(0.,min(p['mean']-p['std'] for p in points))
    hi=max(p['mean']+p['std'] for p in points)
    margin=.025*(hi-lo)
    ticks=tuple(map(float,MaxNLocator(nbins=5,min_n_ticks=4).tick_values(lo-margin if lo<0 else 0,hi+margin)))
    return (ticks[0],ticks[-1]),ticks

def apply_scale(ax, metric, *, time_axis=True, task='open', groups=(), tag=None):
    if metric == 'reward': metric = 'return'
    if metric == 'approx_kl':
        assert groups, 'KL panels require explicit configuration IDs'
        limits,ticks=kl_scale(tuple(groups))
    else:
        limits,ticks=Y_LIMITS[metric],Y_TICKS[metric]
    ax.set_yscale('linear');ax.set_ylim(*limits);ax.set_yticks(ticks)
    if time_axis:
        ax.set_xscale('linear');ax.set_xlim(*X_LIMITS[task]);ax.set_xticks(X_TICKS[task])
    if tag:
        AXIS_RECORDS.append({'panel':tag,'metric':metric,'xlim':list(ax.get_xlim()),'ylim':list(ax.get_ylim()),'xticks':list(map(float,ax.get_xticks())),'yticks':list(map(float,ax.get_yticks())),'xscale':ax.get_xscale(),'yscale':ax.get_yscale(),'time_axis':time_axis,'task':task,'groups':list(groups)})
