# Developer: Vance Osness

# Title: Evolving Generations of Rock Throwing Simulation

# Abstract
This project is an implementation of the genetic algorithm, simulating generations of monkeys throwing rocks at a set target. The monkeys are the individuals of the population and their genomes are made up of two genes: angle and speed. The angle and speed represent the parameters of each monkey's throw. The fitness of a monkey is determined by how accurate their individual throw was to the set target; by default the top 60% of monkeys sorted by fittness are selected for cross over, to create the next generation of monkeys. The crossover function combines the genes of two parent monkeys to create a child monkey which becomes a member of the next generation. Each bit of a child's gene has a chance to be mutated, which flips the bit, this is to create diversity and prevent premature convergence. All members of the previous generation are excluded from the next generation apart from a chosen percent of elite individuals, this is to ensure that the best approximations are not lost from the population. The generations are plotted in matplotlib and display the trajectories for each individual while listing notable stats. Graphing done in display.py, position and trajectories done in physics.py, genetic algorithm done in genetic_algorithm.py, user prompt done in main.py.

# Instructions
upon running main.py, genetic algorithm parameters will be prompted. If you want to change the target distance, it is recommended to change the maximum speed contained in the genetic_algorithm Individual object, as the difficulty of the simulation in dependant on the maximum range an individual can throw farther than the target. A good ratio between max possible throw and target distance is ~50% further max throw than target distance. 

Parameters explained below. 

# Genetic Parameters
description of repeated genetic parameters through out program


size - (int) constant size of population for the whole simulation
recommended: 150

target - (int) the target distance in meters that the individuals are trying to hit. recommended: 200

max_gen - (int) the max generation before termination if plateau is not hit.
recommended: 100

max_plateau: (int) number of generations with no new best approximation before termination
recommended: 15+

dec_best: (float) the threshold percent(decimal) for selection, determines what top % get to create next generation.
default: 0.6 (60%)

dec_elite: (float) the percent(decimal) of the top individuals that remain in the population across generations.
default: 0.03 (3%)

m: (float) mutation rate, percent(decimal) chance for each allele(bit) of a gene to be flipped
default: 0.03 (3%)

h: (int) constant height in meters of all individuals, is not a gene, only changes trajectory physics.
default: 1

g: (float) gravitational constant for all individuals. 
default: 9.81

