"""Shared linear axes for all final-report and presentation metric panels."""
X_LIMITS = {'close': (0., 250.), 'open': (0., 800.)}  # thousands of environment steps
X_TICKS = {'close': (0, 50, 100, 150, 200, 250), 'open': (0, 200, 400, 600, 800)}
Y_LIMITS = {'return': (-1., 1.5), 'approx_kl': (0., 5.), 'clip_fraction': (0., 100.), 'success': (0., 100.)}
Y_TICKS = {'return': (-1, -.5, 0, .5, 1, 1.5), 'approx_kl': (0, 1, 2, 3, 4, 5), 'clip_fraction': (0, 25, 50, 75, 100), 'success': (0, 20, 40, 60, 80, 100)}
AXIS_RECORDS = []

def apply_scale(ax, metric, *, time_axis=True, task='open', tag=None):
    """Apply identical linear units, bounds, and ticks; never extrapolate data."""
    if metric == 'reward': metric = 'return'
    ax.set_yscale('linear')
    ax.set_ylim(*Y_LIMITS[metric]); ax.set_yticks(Y_TICKS[metric])
    if time_axis:
        ax.set_xscale('linear'); ax.set_xlim(*X_LIMITS[task]); ax.set_xticks(X_TICKS[task])
    peak = None
    marked_above_axis = False
    if metric == 'approx_kl':
        import numpy as np
        peak = float(max((max(line.get_ydata()) for line in ax.lines), default=0))
        if peak > Y_LIMITS[metric][1]:
            marked_above_axis = True
            ax.text(.98, .96, f'Peak mean: {peak:.1f} (above axis)',
                    transform=ax.transAxes, ha='right', va='top', fontsize=8,
                    color='#A45517', bbox=dict(facecolor='white', alpha=.85, edgecolor='none', pad=1.5))
            for line in list(ax.lines):
                xs, ys = np.asarray(line.get_xdata()), np.asarray(line.get_ydata())
                above = ys > Y_LIMITS[metric][1]
                ax.scatter(xs[above], np.full(above.sum(), Y_LIMITS[metric][1]),
                           marker='^', s=16, color='#A45517', clip_on=False, zorder=6)
    if tag:
        AXIS_RECORDS.append({'panel':tag,'metric':metric,'xlim':list(ax.get_xlim()),'ylim':list(ax.get_ylim()),'xticks':list(map(float,ax.get_xticks())),'yticks':list(map(float,ax.get_yticks())),'xscale':ax.get_xscale(),'yscale':ax.get_yscale(),'time_axis':time_axis,'task':task,'peak_mean':peak,'marked_above_axis':marked_above_axis})
