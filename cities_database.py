import sqlite3

def main():
    # Connect to the database
    conn = sqlite3.connect('cities.db')

    # Create a cursor
    cur = conn.cursor()
    
    # Run a simple menu to allow the user to interact with the database
    selection = 1
    while selection != 0:
        print("\n1: Create the Cities table")
        print("2: Add cities to the Cities table")
        print("3: Display all cities")
        print("4: Update a city")
        print("5: Delete a city")
        print("6: Get the total population of all cities")
        print("7: Get the average population of all cities")
        print("8: Get the name of the city with the largest population")
        print("9: Get the name of the city with the smallest population")
        print("0: Exit")
        selection = int(input("Enter your selection: "))

        # Match the user's selection and call the appropriate function
        match selection:
            case 1:
                # Create the Cities table and insert initial data (CREATE)
                createTable(cur)
                conn.commit()

            case 2:
                # Add new entries to the database (INSERT)
                addCities(cur)
                conn.commit()

            case 3:
                # Read and display all entries in the Cities table (READ)
                displayCities(cur)

            case 4:
                # Update an entry in the Cities table (UPDATE)
                updateCity(cur)
                conn.commit()

            case 5:
                # Delete an entry from the Cities table (DELETE)
                deleteCity(cur)
                conn.commit()

            case 6:
                # Get and display the total population of all cities
                print(f"\nTotal Population: {total_population(cur)}")

            case 7:
                # Get and display the average population of all cities
                print(f"\nAverage Population: {average_population(cur):.2f}")

            case 8:
                # Get and display the name of the city with the largest population
                print(f"\nCity with the largest population: {highest_population(cur)}")

            case 9:
                # Get and display the name of the city with the smallest population
                print(f"\nCity with the smallest population: {lowest_population(cur)}")

            case 0:
                # Close the database connection and exit the program (EXIT)
                print("Closing the database connection...\n")

            case _:
                # Handle invalid selections
                print("Invalid selection. Please try again.\n")
    
    # Close the database connection.
    conn.close()

# Function to create the Cities table
def createTable(cur):
    # If the Cities table already exists, drop it
    cur.execute('DROP TABLE IF EXISTS Cities')

    # Create the Cities table
    cur.execute('CREATE TABLE Cities (CityID INTEGER PRIMARY KEY, CityName TEXT, Population INTEGER)')

    # Insert initial data into the Cities table
    print("\nCities Table created! Add some initial data to the table.")
    addCities(cur)

# Function to add entries to the cities database
def addCities(cur):
    # Add entries while the user wants to continue
    again = 'y'
    while again == 'y':
        # Get the city name and population
        cityName = input('\nEnter City Name: ')
        population = int(input('Enter Population: '))
        
        # Add the city to the Cities table.
        cur.execute('''INSERT INTO Cities (CityName, Population)
                       VALUES (?, ?)''',
                       (cityName, population))

        # Add another?
        again = input('Add another city? (y/n): ')

# Function to read and display all entries in the Cities table
def displayCities(cur):
    # Retrieve all current entries in the Cities table
    cur.execute('SELECT * FROM Cities')

    # Fetch all results and display them
    cities = cur.fetchall()
    for city in cities:
        print(f'CityID: {city[0]:3}, CityName: {city[1]:<20}, Population: {city[2]:10}')

# Function to update an entry in the Cities table
def updateCity(cur):
    # Get a city ID from the user
    cityID = int(input('Enter a city ID: '))

    # Get the city name and population
    cur.execute('''SELECT CityName, Population FROM Cities
                   WHERE CityID == ?''', (cityID,))
    results = cur.fetchone()

    # If the city ID was found, continue...
    if results != None:
        # Print the current population
        print(f'The current population for {results[0]} '
              f'is {results[1]}')

        # Get the new population.
        newPopulation = float(input('Enter the new population: '))

        # Update the population in the Cities table
        cur.execute('''UPDATE Cities
                       SET Population = ?
                       WHERE CityID == ?''',
                       (newPopulation, cityID))
        print('The population was changed.')
    else:
        # Error message.
        print(f'City ID {cityID} not found.')

# Function to delete an entry from the Cities table
def deleteCity(cur):
    # Get the city ID to delete
    cityID = int(input('Enter the CityID of the city to delete: '))
    
    # Get the name and population of the city
    cur.execute('''SELECT CityName FROM Cities
                   WHERE CityID == ?''', (cityID,))
    results = cur.fetchone()

    # If the city ID was found, continue...
    if results != None:
        # Confirm that the user wants to delete
        sure = input(f'Are you sure you want to delete '
                     f'{results[0]}? (y/n) ')
        
        # If so, delete the entry
        if sure.lower() == 'y':
            cur.execute('''DELETE FROM Cities
                           WHERE CityID == ?''',
                           (cityID,))
            print('The city was deleted.')
    else:
        # Error message
        print(f'City ID {cityID} not found.')

# Function to return the total population of all cities
def total_population(cur):
    # Get the total population of all cities
    cur.execute('SELECT SUM(Population) FROM Cities')
    total = cur.fetchone()[0]

    # return the result
    return total

# Function to return the average population of all cities
def average_population(cur):
    # Get the average population of all cities
    cur.execute('SELECT AVG(Population) FROM Cities')
    average = cur.fetchone()[0]

    # return the result
    return average

# Function to return the name of the city with the largest population
def highest_population(cur):
    # Get the name of the city with the largest population
    cur.execute('''SELECT CityName FROM Cities
                   WHERE Population == (SELECT MAX(Population) FROM Cities)''')
    highest = cur.fetchone()[0]

    # return the result
    return highest

# Function to return the name of the city with the smallest population
def lowest_population(cur):
    # Get the name of the city with the smallest population
    cur.execute('''SELECT CityName FROM Cities
                   WHERE Population == (SELECT MIN(Population) FROM Cities)''')
    lowest = cur.fetchone()[0]

    # return the result
    return lowest

# Execute the main function.
main()
