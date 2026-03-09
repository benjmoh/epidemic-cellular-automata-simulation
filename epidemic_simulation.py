"""
Epidemic Spread Simulation using Cellular Automata

University coursework project exploring epidemic spread dynamics
and intervention strategies such as vaccination, quarantine,
and doctors.

Author: Benjamin Mohaci
"""

import random
import turtle
import copy
import matplotlib.pyplot as plt


#Store Simulation Data

sim_data = {"time_steps": [], "infected": [], "fatalities": [], "recovered": []}

# Grid size

grid_size = 100
cell_size = 800 / grid_size

# Initialize grid with all cells healthy

grid = [[{"state": 'H', "time": 0} for _ in range(grid_size)] for _ in range(grid_size)]

#Initialize counter for plotting data

counter = 0

#Main function for running simulation
    
def main(vaccinated_rate, doctor_rate, quarantine_rate, intervention_method):
    global infection_chance

    # Infection rate (5% of initial cells are diseased)

    infection_rate = 0.05

    #Infection chance (30% chance for an infected cell to infect a healthy cell)
    infection_chance = 0.3

    num_diseased = int(grid_size * grid_size * infection_rate) 

    #Fatality rate (0.2% chance per tick of infected cell being a fatality)

    fatality_rate = 0.002

    print(f"\nInitial infected: {infection_rate*100}%\nChance of fatality: {fatality_rate*100}%(per tick)\nTime to recover: Normal distribution with a mean of 10s and a standard deviation of 2 to account for different age/fitness of cells.\nChance of infection: {infection_chance*100}%\n")

    
    #20% of cells are vaccinated
    num_vaccinated = int(grid_size * grid_size * vaccinated_rate)

    
    #5% of cells are doctors
    num_doctors = int(grid_size * grid_size * doctor_rate)

    #30% chance per tick for doctor to heal neighbour infected cell
    doctor_heal_chance = 0.3
   
    #How long a cell is qurantined for in time steps
    quarantine_duration = 1

    

    # Randomly place diseased cells on the grid

    for _ in range(num_diseased):

        x = random.randint(0, grid_size - 1)

        y = random.randint(0, grid_size - 1)
        
        recovery_time = max(0, random.gauss(10, 2)) #Normal distribution around mean 10, only positive numbers
                           
        grid[y][x] = {"state" : "D" , "time" : 0, "recovery_time": recovery_time}  # Mark the cell as diseased


    # Randomly place vaccinated cells on the grid

    for _ in range(num_vaccinated):
        
        x = random.randint(0, grid_size - 1)

        y = random.randint(0, grid_size - 1)

        while grid[y][x]["state"] != 'H': #Only placing vaccinated cells on healthy cells, not replacing the intital infected cells

            x = random.randint(0, grid_size - 1)

            y = random.randint(0, grid_size - 1)
        
                           
        grid[y][x]["state"] = 'V' #Mark the cell as vaccinated

    # Randomly place Doctor cells on the grid

    doctor_cooldown = 10 #Cooldown after doctor successfully heals an infected cell

    #Information about the intervention methods printed to the console for the user
    if intervention_method == 'Doctors Intervention':
        print("Doctors have a chance of healing infected neighbour cells. Doctors are immune to infection due to PPE. The doctor has to rest after successfully healing a cell (cooldown)")
        print(f"Doctor healing chance: {doctor_heal_chance * 100}%\nDoctor cooldown: {doctor_cooldown} time step(s)")
    elif intervention_method == 'Quarantine Intervention':
        print("Infected cells have a chance of being quarantined. Quarantined cells can not spread the virus. They are released after a duration.")
        print(f"Quarantine duration: {quarantine_duration/0.1} tick(s)")
    elif intervention_method == 'Vaccine Intervention':
        print("Vaccinated cells are immune to the virus.")


    #Randomly place doctor cells on the grid

    for _ in range(num_doctors):
        
        x = random.randint(0, grid_size - 1)

        y = random.randint(0, grid_size - 1)

        while grid[y][x]["state"] != 'H': #Only placing doctor cells on healthy cells, not replacing the initial infected cells

            x = random.randint(0, grid_size - 1)

            y = random.randint(0, grid_size - 1)
        
                           
        grid[y][x] = {"state": 'DR', "cooldown": 10} #Mark the cell as a doctor
 


    #Initialise turtle properties

    screen = turtle.Screen()
    shape_size = cell_size / 20
    turtle.shape("square")
    turtle.shapesize(shape_size)
    turtle.up()
    turtle.setup(1100,1100)
    turtle.title("Epidemic Spread Simulation")
    turtle.hideturtle()
    turtle.speed(0)
    turtle.tracer(0,0)
        
    #Function to visualise the grid

    def visualise(grid):
        for i in range(grid_size):
            for j in range(grid_size):
                x = i * cell_size -  (grid_size * cell_size) / 2
                y = j * cell_size - (grid_size * cell_size) / 2
                turtle.goto(x,y)
                state = grid[i][j]["state"]
                if(state == 'H'): #Healthy 
                    turtle.color('black','white')
                elif state == 'D': #Diseased
                    turtle.color('black','red')
                elif state == 'R': #Recovered
                    turtle.color('black','green')
                elif state == 'V': #Vaccinated
                    turtle.color('black','purple')
                elif state == 'X': #Fatality
                    turtle.color('black','black')
                elif state == 'Q': #Quarantined
                    turtle.color('black','gray')
                elif state == 'DR': #Doctor
                    turtle.color('black', 'blue')
                turtle.stamp()

    

    visualise(grid)

    #Add legend in the turtle window
    def draw_legend():
        turtle.penup()
        turtle.goto(-500, 350) 
        turtle.color("black")
        turtle.write("LEGEND:", font=("Arial", 12, "bold"))

        legend = {
            "white": ("Healthy", -500),
            "red": ("Diseased", -500),
            "black": ("Fatality", -500),
            "purple": ("Vaccinated", -500),
            "gray": ("Quarantined", -500),
            "blue": ("Doctor", -500),
            "green": ("Recovered", -500)
        }

        y_offset = 20  # Space between rows
        box_size = 15  # Size of the color box

        for color, (cell_type, x) in legend.items():
            # Position for the color box
            turtle.goto(x, 350 - y_offset)
            turtle.pendown()
            turtle.fillcolor(color)
            turtle.begin_fill()
            for _ in range(4):  # Draw a small square
                turtle.forward(box_size)
                turtle.right(90)
            turtle.end_fill()
            turtle.penup()

            
            turtle.goto(x + 25, 350 - y_offset - box_size)  
            turtle.write(cell_type, font=("Arial", 10, "normal"))

            y_offset += 25  # Move down for the next row


   #Add title in the turtle window
    def draw_title(method):
        turtle.penup()
        turtle.goto(0, 425) #Above the simulation
        turtle.color("black")
        turtle.write(f"Epidemic Simulation Using {method}", align="center", font=("Arial", 16, "bold"))
        turtle.hideturtle()





    #Checks all 8 neighbours around the cell (x, y) and counts how many are infected ('D')

    def check_infected_neighbours(x,y):
        number_of_infected = 0
        
        for i in range(max(x-1,0),min(x+1,grid_size-1)+1):
            for j in range(max(y-1,0),min(y+1,grid_size-1)+1):
                if(grid[i][j]["state"] == 'D'):
                    number_of_infected += 1
                    
        if(grid[x][y]["state"] == 'D'):
            number_of_infected -= 1
        

        return number_of_infected


    
    #Determine if an infected cell becomes a fatality based on the fatality rate
    def fatality(x,y):
        if random.random() < fatality_rate:
            return True
        else:
            return False




    #Determine if an infected cell becomes quarantined based on the quarantine rate
    def quarantine(x,y):
        if random.random() < quarantine_rate:
            return True
        else:
            return False



    # Add a counter to control plotting frequency
    counter = 0
    
    def update():  # Update the cells
        

        
        global no_spread_ticks
        global grid
        global counter
        global infection_chance
        
        counter += 1

        newgrid = copy.deepcopy(grid)

        #Initialise data to be stored for plotting
        infected_count = 0
        fatality_count = 0
        recovered_count = 0

        #Cycle through the grid
        for i in range(grid_size):
            for j in range(grid_size):
                if grid[i][j]["state"] == 'H': #If cell is healthy
                    k = check_infected_neighbours(i, j)
                    if k > 2:  # If cell has at least 3 infected neighbors
                        if random.random() < infection_chance: #30% chance to infect
                            recovery_time = max(0, random.gauss(20, 2))  # Normal distribution around mean 10
                            newgrid[i][j] = {"state": 'D', "time": 0, "recovery_time": recovery_time} #Mark healthy cell as diseased

                            is_quarantined = quarantine(i, j) #Determine if cell should become quarantined
                            if is_quarantined:
                                newgrid[i][j]["state"] = 'Q' #Mark the cell as quarantined

                elif grid[i][j]["state"] == 'DR': #If cell is a doctor
                    if newgrid[i][j]["cooldown"] > 0: #If on cooldown
                        newgrid[i][j]["cooldown"] -= 1 #Reduce cooldown

                elif grid[i][j]["state"] == 'D': #If cell is diseased
                    infected_count += 1 #Store count of infected for plotting later
                    for x in range(max(i - 1, 0), min(i + 1, grid_size - 1) + 1):
                        for y in range(max(j - 1, 0), min(j + 1, grid_size - 1) + 1):
                            if grid[x][y]["state"] == "DR" and grid[x][y]["cooldown"] == 0: #If infected cell is neighbouring a doctor that isn't on cooldown
                                if random.random() < doctor_heal_chance:
                                    newgrid[i][j]["state"] = 'R'  # The infected cell is healed and recovers
                                    newgrid[x][y]["cooldown"] = doctor_cooldown  # Doctor enters cooldown
                                break  # One doctor heals at a time

                    is_dead = fatality(i, j) #Call function to determine if cell should be fatal
                    if is_dead and grid[i][j]["state"] == 'D': #If function returns true and the current cell is diseased
                        newgrid[i][j]["state"] = 'X' #Mark cell as a fatality
                    else:
                        new_time = grid[i][j]["time"] + 0.1 
                        if new_time >= grid[i][j]["recovery_time"]: #If recovery time surpasses
                            newgrid[i][j] = {"state": 'R', "time": 0, "recovery_time": grid[i][j]["recovery_time"]} #Mark cell as recovered
                        else:
                            newgrid[i][j]["time"] = new_time
                elif grid[i][j]["state"] == 'Q':
                    newgrid[i][j]["time"] += 0.1
                    if newgrid[i][j]["time"] >= quarantine_duration: #If quarantine duration surpasses
                        newgrid[i][j]["state"] = 'R' #Mark cell as recovered
                elif grid[i][j]["state"] == 'X': #If current cell is a fatality
                    fatality_count += 1 #Store count of fatality for plotting later
                elif grid[i][j]["state"] == 'R': #If current cell is recovered
                    recovered_count += 1 #Store count of recovered for plotting later

        #Append data collected in current cycle to sim_data for plotting 
        sim_data["time_steps"].append(len(sim_data["time_steps"])) 
        sim_data["infected"].append(infected_count)
        sim_data["fatalities"].append(fatality_count)
        sim_data["recovered"].append(recovered_count)
        
        grid = copy.deepcopy(newgrid)
        turtle.clear()
        visualise(grid)
        draw_legend()
        draw_title(intervention_method)
        

        #Utilizing a counter to prevent the simulation and plotting proccesses from clashing
        if counter >= 50:  # If counter reaches 50, then plot the results
            screen.ontimer(lambda:plot_results(intervention_method), 100)  # Schedule plotting.
            counter = 0  # Reset counter after plotting
            screen.ontimer(update, 100)  # Schedule the next update after plotting the data
        else:
            screen.ontimer(update, 100)  # Continue scheduling updates every 100 ms



      

        

    update()
    screen.mainloop()


#Plot data to the screen
def plot_results(intervention_method):
    plt.close()  # Clear the figure, so it can be redrawn
    fig, axs = plt.subplots(2, 2, figsize=(8, 6))

    #Create title for data
    fig.suptitle(f"Simulation Data Using {intervention_method}", fontsize=14, fontweight='bold')

    # Subplot 1: Rate of infection spread including the peak infection
    axs[0, 0].plot(sim_data["time_steps"], sim_data["infected"], label="Infection Rate", color="red")
    axs[0, 0].set_xlabel("Time")
    axs[0, 0].set_ylabel("Infected")
    axs[0, 0].set_title("Rate of Infection Spread")
    axs[0, 0].legend()

    # Display the Peak Infection
    peak_infection = max(sim_data["infected"])  # Get the peak infection value
    axs[0, 0].text(0.1, 0.9, f"Peak Infection: {peak_infection}", ha='left', va='top', fontsize=12, color="blue", transform=axs[0, 0].transAxes)



    # Subplot 2: Rate of recovery
    axs[0, 1].plot(sim_data["time_steps"], sim_data["recovered"], label="Recovery Rate", color="green")
    axs[0, 1].set_xlabel("Time")
    axs[0, 1].set_ylabel("Recovered")
    axs[0, 1].set_title("Rate of Recovery")
    axs[0, 1].legend()

    # Subplot 3: Rate of fatality
    axs[1, 0].plot(sim_data["time_steps"], sim_data["fatalities"], label="Fatality Rate", color="black")
    axs[1, 0].set_xlabel("Time")
    axs[1, 0].set_ylabel("Fatalities")
    axs[1, 0].set_title("Rate of Fatality")
    axs[1, 0].legend()

    # Subplot 4: Hide axes since it's not used
    axs[1, 1].axis("off")

    # Adjust layout to prevent overlap
    plt.tight_layout()

    # Redraw the figure and update the plot
    plt.pause(0.1)





#Welcome user and prompt them which intervention strategy they would like to use in the simulation
while True:
            
    userInput = input("Welcome to my Epidemic Spread Simulation!\nNo Intervention: 'N/A'\nVaccine: 'V'\nQuarantine: 'Q'\nDoctors: 'DR'\nChoose wisely!\n")
    userInput = userInput.upper()
    if userInput == 'N/A':
        print("\nRunning simulation with no intervention strategies...")
        main(0,0,0, "No Intervention Stategy") #Run simulation with no intervention strategies
        break
    elif userInput =='V':
        print("\nRunning simulation with 20% Vaccinated...")
        main(0.2,0,0, "Vaccine Intervention") #Run simulation with 20% Vaccinated
        break
    elif userInput == 'Q':
        print("\nRunning simulation with 10% Quarantine chance for infected...")
        main(0,0,0.2, "Quarantine Intervention") #Run simuattion with 20% Quarantine chance
        break
    elif userInput == 'DR':
        print("\nRunning simulation with 5% Doctors...")
        main(0,0.05,0, "Doctors Intervention") #Run simulation with 5% Doctors
        break
    else:
        print("\nIncorrect input. Try again!\n") #Prompt user to try again if input didn't meet requirements






            
    
            
    



