import matplotlib.pyplot as plt
import matplotlib as mpl
import pandas as pd
from matplotlib.animation import FuncAnimation
from matplotlib import font_manager, rcParams
from CDSDataCleaner import barGraphData
from CDSDataInterpolator import interpolateData

# Filename
filename = "CDSCompilation.csv"

# Video settings
dpi = 100 # depth per inch
plt.rcParams['figure.dpi'] = dpi
plt.rcParams['savefig.dpi'] = dpi
reso = 20

# General graph settings
fig, ax = plt.subplots(figsize=(15, 8)) # 12in x 8in picture
font_path = "AvenirNext-DemiBold.ttf"
font_manager.fontManager.addfont(font_path)

prop = font_manager.FontProperties(fname=font_path)
plt.rcParams["font.family"] = prop.get_name()

# Aesthetics
backgroundcolor = "#210124"
textcolor = "#76818E"
spinecolor = textcolor
gridcolor = "#4D545D"

data = barGraphData(filename)

interpolatedDataDf = interpolateData(filename)

def update(frame):
    ax.clear()

    columns = list(reversed([i[0] for i in data]))
    values = list(reversed(interpolatedDataDf.iloc[frame].values))

    # Gradient setup
    cmap = mpl.colors.LinearSegmentedColormap.from_list('mycmap', ['#DCD67F','#dc7f7f'])  # Or create custom: mpl.colors.LinearSegmentedColormap.from_list('mycmap', ['#FF9100','#FFC880'])
    norm = mpl.colors.Normalize(vmin=min(values), vmax=max(values))

    # Draw gradient bars
    for i, (col, val) in enumerate(zip(columns, values)):
        # Draw a thin gradient rectangle using imshow
        ax.barh(col, val, color=cmap(norm(val)), edgecolor=None, zorder=3)

    ax.set_xlim(0, 3.3)
    ax.grid(axis='x', zorder=0, color=gridcolor)
    ax.set_title("Relative Importance of Factors in T20 Admissions", color=textcolor)
    ax.set_xlabel("Factor Importance", color=textcolor)
    fig.patch.set_facecolor(backgroundcolor)
    ax.set_facecolor(backgroundcolor)
    ax.spines[['right', 'top', 'bottom']].set_visible(False)
    ax.spines[['left']].set_linewidth(2)
    ax.spines['left'].set_color(spinecolor)
    ax.spines['left'].set_zorder(4)
    ax.tick_params(axis='both', which='major', labelsize=11, width=0, colors=textcolor)
    ax.tick_params(axis='y', which='major', width=0)

    for bar in ax.patches:
        width = bar.get_width()  # Length of the bar
        if width != 0:
            ax.text(
                width,                 # x-coordinate: end of the bar
                bar.get_y() + bar.get_height() / 2,  # y-coordinate: center of the bar
                str(round(width, 2)),            # Text to display
                ha='left',             # Horizontal alignment to the left of the x-coordinate
                va='center',           # Vertically center the text
                fontsize=12,
                color=textcolor
            )

    return ax

ani = FuncAnimation(
    fig=fig,
    func=update,
    frames=len(interpolatedDataDf),
    interval=5 # in ms
)
ani.save('animatedBarGraph.gif', fps=reso)