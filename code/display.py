import sys
import random
import math
import pymunk
import pygame
import genetic_algorithm as genetic
import physics
import matplotlib.pyplot as plt




def plot_population(generation,key,target, rws=True):
    plt.figure(figsize=(14, 9))
    #variables to track stats during simulation
    dist_sum = 0
    
    x_best = []
    y_best = []
    median = None
    x_median = 0
    y_median = 0

    if rws:
        generation = genetic.rws_selection(generation)
# Starts strictly at y=0 and stops at y=15
    for i in range(len(generation)):
        x, y, times = physics.trajectory(generation[i], 0.1)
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
    plt.axvline(target)
    plt.axhline(0,color='black')

    #labels
    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Height (m)")
    plt.title(f"Generation {key} Trajectories")
    plt.legend(loc='upper left')

    #display stats
    fig = plt.gcf()
    fig.text(0.08, 0.96,
         
         f"Best Distance: {best_dist:.4f}   Best Fitness: {generation[0].fitness:.4f}\n"
         f"Average Distance: {average_dist:.4f}   Average Fitness: {genetic.avg_fitness(generation):.4f}\n"
         f"Median Distance: {median_dist:.4f}   Median Fitness: {median.fitness:.4f}",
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

    mng = plt.get_current_fig_manager()
    mng.window.state('zoomed')
    plt.show()


def main():
    target = 200
    generations = genetic.simulate_generations(150, target, 500, 15, 0.5, 0.03, 0.03)[0]

    for key in generations:
        plot_population(generations[key], key, target)

    return

if __name__ == "__main__":
    main()