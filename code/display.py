import sys
import random
import math
import pymunk
import pygame
import genetic_algorithm as genetic
import physics
import matplotlib.pyplot as plt




def plot_population(generation,key,target, rws=True):
    #variables to track stats during simulation
    dist_sum = 0
    
    x_best = []
    y_best = []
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
            x_median = x
            y_median = y
            continue
        plt.plot(x, y,color='gray', linestyle='-', linewidth=1.0)

    #best and median trajectories
    plt.plot(x_median,y_median,'r',label='median monkey')
    plt.plot(x_best, y_best,color='g',linewidth=3.0,label='best monkey')

    #plot the target and x axis
    plt.axvline(target)
    plt.axhline(0,color='black')

    #labels
    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Height (m)")
    plt.title(f"Generation {key} Trajectories")
    plt.legend()

    #set the default bottom of the figure to be at x=0
    ax = plt.gca()
    ax.relim()
    ax.autoscale_view()
    ax.set_ylim(bottom=0)

    plt.grid(True)
    plt.show()


def main():
    target = 250
    generations = genetic.simulate_generations(100, 250, 500, 10)[0]

    average_fit = []
    for key in generations:

        plot_population(generations[key], key, target)

    return

if __name__ == "__main__":
    main()