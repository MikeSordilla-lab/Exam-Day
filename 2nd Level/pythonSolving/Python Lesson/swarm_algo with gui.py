import numpy as np
import random
import time
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Particle:
    def __init__(self, bounds, num_warehouses):
        self.position = np.array([
            [random.uniform(bounds[i][0], bounds[i][1]) for i in range(len(bounds))] 
            for _ in range(num_warehouses)
        ])
        self.velocity = np.array([
            [random.uniform(-1, 1) for _ in range(len(bounds))] 
            for _ in range(num_warehouses)
        ])
        self.best_position = np.copy(self.position)
        self.best_score = float('inf')

def total_distance(warehouses, residences):
    return sum(min(np.linalg.norm(warehouse - np.array(res), ord=2) for warehouse in warehouses) for res in residences)

def pso(residences, bounds, num_warehouses=3, num_particles=30, max_iterations=100, w=0.5, c1=1.5, c2=1.5):
    swarm = [Particle(bounds, num_warehouses) for _ in range(num_particles)]
    global_best_position = None
    global_best_score = float('inf')
    
    for iteration in range(max_iterations):
        print(f"Iteration {iteration + 1}")
        for particle in swarm:
            score = total_distance(particle.position, residences)
            print(f"Particle Positions: {particle.position}, Score: {score}")
            
            if score < particle.best_score:
                particle.best_score = score
                particle.best_position = np.copy(particle.position)
            
            if score < global_best_score:
                global_best_score = score
                global_best_position = np.copy(particle.position)
        
        print(f"Global Best Positions: {global_best_position}, Best Score: {global_best_score}\n")
        
        for particle in swarm:
            inertia = w * particle.velocity
            cognitive = c1 * random.random() * (particle.best_position - particle.position)
            social = c2 * random.random() * (global_best_position - particle.position)
            particle.velocity = inertia + cognitive + social
            particle.position += particle.velocity
            
            for i in range(num_warehouses):
                for j in range(len(bounds)):
                    particle.position[i][j] = np.clip(particle.position[i][j], bounds[j][0], bounds[j][1])
                
    return global_best_position, global_best_score

def display_result(residences, warehouses):
    root = tk.Tk()
    root.title("Warehouse Location Optimization")
    
    fig, ax = plt.subplots()
    residences = np.array(residences)
    warehouses = np.array(warehouses)
    
    ax.scatter(residences[:, 0], residences[:, 1], c='blue', label='Residences')
    ax.scatter(warehouses[:, 0], warehouses[:, 1], c='red', marker='s', label='Warehouses')
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_title("Optimal Warehouse Locations")
    ax.set_xlabel("X Coordinate")
    ax.set_ylabel("Y Coordinate")
    ax.legend()
    
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.get_tk_widget().pack()
    canvas.draw()
    
    root.mainloop()

if __name__ == "__main__":
    residences = [(2, 3), (5, 6), (8, 8), (3, 7), (6, 2)]  # Example residential locations
    bounds = [(0, 10), (0, 10)]  # Bounds for warehouse positions
    
    start_time = time.time()
    best_positions, best_score = pso(residences, bounds, num_warehouses=3)
    end_time = time.time()
    
    print(f"Optimal warehouse locations: {best_positions}")
    print(f"Total distance: {best_score}")
    print(f"Time Complexity: O({len(residences)} * {30} * {100})")
    print(f"Execution Time: {end_time - start_time:.6f} seconds")
    
    display_result(residences, best_positions)
