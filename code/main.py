import genetic_algorithm as genetic
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
import display


#collect user input and run simulation
def main():
    default = input("Would you like to use recommended parameters? (y/n): ")
    if default == "y":
        display.plot_simulation(True,150,200,100,15)
        return

    rws = input("only show selected populations(reduces noise)(y/n): ")
    size = int(input("population size: "))
    target = int(input("target distance: "))
    max_gen = int(input("max generation: "))
    max_plateau = int(input("max plateau: "))
    dec_best = float(input("percent best selected(decimal): "))
    dec_elite = float(input("percent elite(decimal): "))
    m = float(input("mutation chance(decimal): "))
    h = int(input("monkey height(meters): "))
    g = float(input("gravity: "))

    if rws == "y":
        rws = True
    else:
        rws = False

    display.plot_simulation(rws,size,target,max_gen,max_plateau,dec_best,dec_elite,m,h,g)
    
if __name__ == "__main__":
    main()