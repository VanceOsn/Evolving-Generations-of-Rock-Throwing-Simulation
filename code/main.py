import genetic_algorithm as genetic
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
import display


#collect user input and run simulation
def main():
    default = input("Would you like to use recommended parameters? (y/n): ")
    uniform = input("do you want uniform cross over one point cross? (y/n): ")

    if uniform == "y":
            uniform = True
    else:
        uniform = False

    if default == "y":
        display.plot_simulation(True,150,200,100,15,0.6,0.03,0.03,1,9.81,uniform)
        return
    trunc = input("only show selected populations(reduces noise)(y/n): ")
    size = int(input("population size: "))
    target = int(input("target distance: "))
    max_gen = int(input("max generation: "))
    max_plateau = int(input("max plateau: "))
    dec_best = float(input("percent best selected(decimal): "))
    dec_elite = float(input("percent elite(decimal): "))
    m = float(input("mutation chance(decimal): "))
    h = int(input("monkey height(meters): "))
    g = float(input("gravity: "))

    if trunc == "y":
        trunc = True
    else:
        trunc = False

    

    display.plot_simulation(trunc,size,target,max_gen,max_plateau,dec_best,dec_elite,m,h,g,uniform)
    
if __name__ == "__main__":
    main()