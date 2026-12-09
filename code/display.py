import genetic_algorithm as genetic
import physics
import matplotlib.pyplot as plt
from matplotlib.widgets import Button



#plots one generation
#is wrapped by plot simulation
#trunc dictates data being selected before plotting, (less noise, cut bottom 40% by default)
def plot_population(generation, key, target, fig, ax, trunc=True,h=1,g=9.81):
    ax.clear()
    plt.sca(ax)
    for txt in fig.texts:
        txt.remove()

    #variables to track stats during simulation
    dist_sum = 0
    
    x_best = []
    y_best = []
    median = None
    x_median = 0
    y_median = 0

    if trunc:
        generation = genetic.trunc_selection(generation)

    for i in range(len(generation)):
        x, y, times = physics.trajectory(generation[i], 0.1, h,g)
        dist_sum += generation[i].dist

        if i == 0:#plot later
            x_best = x
            y_best = y
            continue

        if(i == 1): #only label 1 gray line
            plt.plot(x, y,color='gray', linestyle='-', linewidth=1.0,label='other monkeys')
            continue

        if(i == len(generation)//2):#plot later
            median = generation[i]
            x_median = x
            y_median = y
            continue
        plt.plot(x, y,color='gray', linestyle='-', linewidth=1.0)

    #best and median trajectories
    plt.plot(x_median,y_median,'r',label='median monkey')
    plt.plot(x_best, y_best,color='g',linewidth=3.0,label='best monkey')

    best_dist = generation[0].dist
    average_dist = dist_sum/len(generation)
    median_dist = median.dist
    plt.axvline(average_dist,color='b', linestyle='--',linewidth=1.0,label='average distance')
    plt.axvline(median_dist,color='r', linestyle='--',linewidth=1.0,label='median distance')
    plt.axvline(best_dist,color='g', linestyle='--',linewidth=1.0,label='best distance')

    #plot the target and x axis
    plt.axvline(target,label='target distance')
    plt.axhline(0,color='black')

    #labels
    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Height (m)")
    plt.title(f"Generation {key} Trajectories")
    plt.legend(loc='upper left')

    #display stats
    fig.text(0.08, 0.96,
         
         f"Best Distance(m): {best_dist:.4f}   Best Fitness: {generation[0].fitness:.4f}\n"
         f"Average Distance(m): {average_dist:.4f}   Average Fitness: {genetic.avg_fitness(generation):.4f}\n"
         f"Median Distance(m): {median_dist:.4f}   Median Fitness: {median.fitness:.4f}",
         fontsize=11,
         verticalalignment='top',
         bbox=dict(facecolor='white', alpha=0.8))
    fig.subplots_adjust(top=0.82)


    #set the default bottom of the figure to be at x=0
    ax = plt.gca()
    ax.relim()
    ax.autoscale_view()
    ax.set_ylim(bottom=0)

    plt.grid(True)

    

#plot whole simulation
#trunc-bool, whether individuals are run through selection prior to plotting.
def plot_simulation(trunc, size, target, max_gen, max_plateau, dec_best=0.6, dec_elite=0.03, m=0.03, h=1, g=9.81,uniform=True):
    generations = genetic.simulate_generations(
        size, target, max_gen, max_plateau, dec_best, dec_elite, m,h,g,uniform)[0]

    keys = list(generations.keys())

    #plot a figure
    fig, ax = plt.subplots(figsize=(14, 9))
    fig.subplots_adjust(top=0.82, bottom=0.15)

    #list for scope problem
    current = [0]

    def update():
        key = keys[current[0]]

        plot_population(
            generations[key],
            key,
            target,
            fig,
            ax,
            trunc,
            h,
            g
        )
        fig.canvas.draw_idle()

    # Previous button
    def previous(event):
        if current[0] > 0:
            current[0] -= 1
            update()

    #next button
    def next(event):
        if current[0] < len(keys) - 1:
            current[0] += 1
            update()

    #button locations
    ax_previous = fig.add_axes([0.3, 0.04, 0.12, 0.06])
    ax_next = fig.add_axes([0.6, 0.04, 0.12, 0.06])

    btn_previous = Button(ax_previous, 'Previous')
    btn_next = Button(ax_next, 'Next')

    #map buttons
    btn_previous.on_clicked(previous)
    btn_next.on_clicked(next)

    update()

    # maximize window
    mng = plt.get_current_fig_manager()
    mng.window.state('zoomed')

    plt.show()
