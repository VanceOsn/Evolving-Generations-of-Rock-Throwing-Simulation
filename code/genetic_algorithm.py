import random
import math


#Individual class, specifies max values of genomes and genome decoding methods
class Individual: 
    max_speed = 65 #m/s
    max_angle = 90 #degrees
    num_bits = 10

    def __init__(self,angle,speed):
        self.speed = speed
        self.angle = angle
        self.fitness = 0
        self.dist = 0

def get_speed(individual):
    return individual.speed / math.pow(2,Individual.num_bits)*Individual.max_speed

def get_angle(individual):
    return individual.angle / math.pow(2,Individual.num_bits)*Individual.max_angle



#input: population size
#output: list of random Individuals
#generates a random population
def gen_individuals(pop):
    individuals = []
    for i in range(pop):
        r1 = random.getrandbits(Individual.num_bits)
        r2 = random.getrandbits(Individual.num_bits)

        angle_bits = r1
        speed_bits = r2
        individuals.append(Individual(angle_bits,speed_bits))

    return individuals



#input: genome int representation, mutation rate
#output:number of bits mutations on p1
# chance to flip a bit in the genome depending on mutation rate
# use during crossover
def mutation(p1, m=0.01):
    genome1 = p1.speed
    genome2 = p1.angle
    num_mutations = 0

    for i in range(Individual.num_bits):
    #chance for speed mutation
        r1 = random.random()
        r2 = random.random()

        if(r1 < m):
            genome1 ^= (1 << i)
            num_mutations+=1

    #chance for angle mutation
        if(r2 < m):
            genome2 ^= (1 << i)
            num_mutations+=1

    p1.speed = genome1
    p1.angle = genome2
    return num_mutations



#input Individual, Individual
#creates a new child individual from a single point cross over
#crossover position: num_bits // 2
def crossover(p1, p2):
    cross_point = Individual.num_bits // 2
    low_mask = (1 << cross_point) - 1
    high_mask = ~low_mask

    new_angle = (p1.angle & low_mask) | (p2.angle & high_mask)
    new_speed = (p1.speed & low_mask) | (p2.speed & high_mask)

    return Individual(new_angle, new_speed)



#uniform crossover done with random bit masking
#output: returns a new individual from parents
def random_crossover(p1,p2):
    mask = random.getrandbits(Individual.num_bits)
    inv_mask = ~mask

    new_angle = (p1.angle & mask) | (p2.angle & inv_mask)
    new_speed = (p1.speed & mask) | (p2.speed & inv_mask)

    return Individual(new_angle, new_speed)



#input: p1 (individual), target distance, height(default), gravity(default)
#output: fitness of p1 from distance from the target
#rates how fit an individual is, higher = less error/more fit
def fitness(p1, target, h=1, g=9.81):

    angle = get_angle(p1) * (math.pi/180) #convert to rad
    vx = get_speed(p1) * math.cos(angle)
    vy = get_speed(p1) * math.sin(angle)
    
    # f1 = (vx/g)
    # f2 = (vy + math.sqrt(math.pow(vy,2) + 2 * g * h))
    # dist = f1*f2
          
    dist = (vx / g)*(vy + math.sqrt(math.pow(vy,2) + 2 * g * h))
    p1.dist = dist
    delta = math.fabs(target - dist)
    fitness = 1 / (1 + delta)
    p1.fitness = fitness

    return fitness


#output: list of individuals sorted by fitness, reverse order
def sortby_fitness(population, target, h=1, g=9.81):

    for i in population:
        fitness(i,target,h,g)

    return sorted(population, key=lambda Individual: Individual.fitness, reverse=True)


#selects fit indiviudals by truncating at dec_best threshold
#output: returns the selected population of individuals
def trunc_selection(population, dec_best=0.6):
    num_best = int(len(population) * dec_best)
    best=[]
    for i in range(num_best):
        best.append(population[i])

    return best



#main genetic algorithm simulation loop.
#input: uniform-bool, determines if uniform crossover is used(True) or onepoint crossover(False)
#input descriptions in README.md, 
#output: dictionary of generations (generation is a list of individuals), and the best individual
def simulate_generations(size, target, max_gen, max_plateau, dec_best=0.6, dec_elite=0.05, m=0.03, h=1, g=9.81, uniform=True):
    individuals = gen_individuals(size)
    current_gen = 0
    plateau = 0

    individuals = sortby_fitness(individuals,target,h,g)
    current_best = individuals[0]

#generation loop
    data = {}
    data[0] = individuals
    
    while(current_gen < max_gen and plateau < max_plateau):
        #individuals = sortby_fitness(individuals,target)
        selected = trunc_selection(individuals,dec_best)

        children = cross_until(selected, size, m, dec_elite, uniform)

        individuals = sortby_fitness(children,target,h,g)
        #new best?
        if(current_best.fitness >= individuals[0].fitness):
            plateau+=1
        else:
            current_best = individuals[0]
        current_gen+=1
        data[current_gen] = individuals

    # if(plateau >= max_plateau):
    #     print("no improvement for ",plateau," generations")

    # print("\n-best individual-\nangle: ", get_angle(current_best),"\nspeed: ", get_speed(current_best),
    #       "\ndistance from target: ", (1/current_best.fitness)-1)
    
    return data, current_best



#population must be sorted or elites will be random
#input: pop - list of individuals, final size - the desired size after crossing, m-mutation
#dec_elite-decimal percent of elite moved to next gen, uniform- t => use uniform cross f => onepoint cross
def cross_until(pop, final_size, m, dec_elite, uniform=True):
    if uniform:
        cross = random_crossover
    else:
        cross = crossover
    
    paired = set() # p1,p2 and p2,p1 allowed

    num_elite = int(len(pop) * dec_elite)
    new_pop = pop[:num_elite]

    count = len(new_pop)


    while(count != final_size):
        p1 = random.choice(pop)
        p2 = random.choice(pop)
        pair = p1,p2
        if(pair in paired):

            if(reversed(pair) in paired):
                continue
            
            child = cross(p2,p1)
            pair = p2,p1
        else:
            child = cross(p1,p2)

        mutation(child,m)
        new_pop.append(child)
        paired.add(pair)
        count+=1    

    return new_pop

#calculates the average fitness over a generation
#input: generation, list of individuals
#output: average fitness score
def avg_fitness(generation):
    sums = 0
    for i in generation:
        sums += i.fitness
    return sums / len(generation)

#TEST CROSS FUNCTIONS
def test_cross():
    uni_avg_fit = 0
    onep_avg_fit = 0
    uni_avg_best = 0
    onep_avg_best = 0
    for i in range(500):
        uniform = simulate_generations(150,200,100,15,0.6,0.05,0.03,1,9.81,True)[0]
        one_point = simulate_generations(150,200,100,15,0.6,0.05,0.03,1,9.81,False)[0]
        key_u=list(uniform.keys())[-1]
        key_o=list(one_point.keys())[-1]

        uni_avg_best += trunc_selection(uniform[key_u])[0].fitness
        uni_avg_fit += avg_fitness(trunc_selection(uniform[key_u]))

        onep_avg_best += trunc_selection(one_point[key_o])[0].fitness
        onep_avg_fit += avg_fitness(trunc_selection(one_point[key_o]))

    print("\n\n\n")
    print("uniform avg_best: ", uni_avg_best/500)
    print("onep avg_best: ", onep_avg_best/500)
    print("\nuniform avg_fit: ", uni_avg_fit/500)
    print("onep_avg_fit: ", onep_avg_fit/500)
