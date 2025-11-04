import matplotlib.pyplot as plt
import numpy as np

def latex_fonts(y_scale=1.0, font_size=10, tot_scale=1.0):
    fig_width_pt = 418.25368  # Get this from LaTeX using \showthe\columnwidth
    inches_per_pt = 1.0/72.27               # Convert pt to inch
    golden_mean = (np.sqrt(5)-1.0)/2.0         # Aesthetic ratio
    fig_width = fig_width_pt*inches_per_pt  # width in inches
    fig_height = fig_width*golden_mean*y_scale      # height in inches
    fig_size =  [fig_width*tot_scale,fig_height*tot_scale]
    plt.rcParams['text.usetex'] = True
    plt.rcParams['axes.titlepad'] = font_size 
    plt.rcParams.update({
        'font.family': 'euclid',
        'font.weight': 'bold',
        'font.size': font_size,       
        'axes.labelsize': font_size,  
        'axes.titlesize': font_size,  
        'xtick.labelsize': font_size, 
        'ytick.labelsize': font_size,
        'ytick.left': True,
        'xtick.bottom': True,
        'ytick.right': True,
        'xtick.top': True,
        'legend.fontsize': font_size, 
        'figure.titlesize': font_size,
        'legend.fontsize': font_size,
        'figure.figsize': fig_size
    })
    # Ticks inside
    plt.rcParams['xtick.direction'] = 'in'
    plt.rcParams['ytick.direction'] = 'in'
    plt.rcParams['xtick.major.size'] = 4  # adjust tick length if you want
    plt.rcParams['ytick.major.size'] = 4
    plt.rcParams['xtick.minor.size'] = 2
    plt.rcParams['ytick.minor.size'] = 2