# Developer: Vance Osness

# Title: Evolving Generations of Rock Throwing Simulation

# Abstract
This project is an implementation of the genetic algorithm, simulating generations of monkeys throwing rocks at a set target. The monkeys are the individuals of the population and their genomes are made up of two genes: angle and speed. The angle and speed represent the parameters of each monkey's throw. The fitness of a monkey is determined by how accurate their individual throw was to the set target; by default the top 60% of monkeys sorted by fittness are selected for cross over, to create the next generation of monkeys. The crossover function combines the genes of two parent monkeys to create a child monkey which becomes a member of the next generation. Each bit of a child's gene has a chance to be mutated, which flips the bit, this is to create diversity and prevent premature convergence. All members of the previous generation are excluded from the next generation apart from a chosen percent of elite individuals, this is to ensure that the best approximations are not lost from the population. The generations are plotted in matplotlib and display the trajectories for each individual while listing notable stats. Graphing done in display.py, position and trajectories done in physics.py, genetic algorithm done in genetic_algorithm.py, user prompt done in main.py.

# Instructions
upon running main.py , genetic algorithm parameters will be prompted

