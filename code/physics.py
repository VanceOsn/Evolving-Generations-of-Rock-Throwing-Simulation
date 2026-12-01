import sys
import random
import math
import pymunk
import pygame
import genetic_algorithm as genetic


def position(p1, t, height=1, g=9.81):
    angle = genetic.get_angle(p1) * (math.pi/180) #convert to rad
    vx = genetic.get_speed(p1) * math.cos(angle)
    vy = genetic.get_speed(p1) * math.sin(angle)

    x = vx*t
    y = height + (vy * t) - (0.5 * g * (t**2))
    return x,y

def trajectory(p1, t_interval, height=1, g=9.81):
    t = 0
    y = height
    x_positions = []
    y_positions = []
    times = []

    while y > 0:
        coords = position(p1,t,height,g)
        x_positions.append(coords[0])
        y_positions.append(coords[1])
        times.append(t)
        t += t_interval
        y = coords[1]
    x_positions[-1] = p1.dist
    y_positions[-1] = 0

    return x_positions, y_positions, times


def main():
    p1 = genetic.gen_individuals(1)[0]

    positions_x, positions_y, times = trajectory(p1,1)
    for i in range(len(times)):
        t = times[i]
        print("x at time:", t, positions_x[i])
        print("y at time:", t, positions_y[i])
        print()
         
    return
if __name__ == "__main__":
        main()