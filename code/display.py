import sys
import random
import math
import pymunk
import pygame
import genetic_algorithm as genetic
import physics
import matplotlib.pyplot as plt




def plot_population(generation):
    for p1 in generation:
        x, y, times = physics.trajectory(p1, 0.1)
        plt.plot(x, y)

    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Height (m)")
    plt.title("Population Trajectories")

    plt.grid(True)
    plt.show()


def main():
    dict = genetic.simulate_generations(100, 250, 50, 10)[0]
    generation = dict[list(dict.keys())[-1]]

    plot_population(generation)
    return

if __name__ == "__main__":
    main()