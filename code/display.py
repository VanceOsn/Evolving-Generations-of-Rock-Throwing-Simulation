import sys
import random
import math
import pymunk
import pygame
import genetic_algorithm as genetic
import physics
import matplotlib.pyplot as plt
import numpy as np




def plot_population(generation,key,target):
    #variables to track stats during simulation
    dist_sum = 0
    
    x_best = []
    y_best = []
    x_median = 0
    y_median = 0

# Starts strictly at y=0 and stops at y=15
    for i in range(len(generation)):
        x, y, times = physics.trajectory(generation[i], 0.1)
        dist_sum += generation[i].dist

        if i == 0:#plot later
            x_best = x
            y_best = y
            continue

        if(i == len(generation)//2):#plot later
            x_median = x
            y_median = y
            continue
        plt.plot(x, y,color='gray', linestyle='-', linewidth=1.0)

    #best and median trajectories
    plt.plot(x_median,y_median,'r')
    plt.plot(x_best, y_best,color='g',linewidth=3.0)

    #plot the target and x axis
    plt.axvline(target)
    plt.axhline(0,color='black')

    #labels
    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Height (m)")
    plt.title(f"Generation {key} Trajectories")

    #set the default bottom of the figure to be at x=0
    ax = plt.gca()
    ax.relim()
    ax.autoscale_view()
    ax.set_ylim(bottom=0)

    plt.grid(True)
    plt.show()


def main():
    dict = genetic.simulate_generations(100, 250, 500, 50, 0.5, 0.05,0.05)[0]

    key = list(dict.keys())[-1]
    generation = dict[key]

    plot_population(generation,key,250)
    return

if __name__ == "__main__":
    main()