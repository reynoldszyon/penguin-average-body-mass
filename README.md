Penguin Average Body Mass Analysis
# Project Overview
This project uses the Penguins dataset from Kaggle to analyze and compare the average body mass of different penguin species.

The purpose of this program is to use Python to read, organize, and process data from a CSV file. The program groups penguins by species, calculates the average body mass for each species, and saves the results into a new CSV file.

# Research Question for the program
What is the average body mass (in grams) of each penguin species?

# Dataset
The dataset used for this project is the Penguins Dataset from Kaggle.

The dataset contains information about three penguin species:
- Adelie
- Chinstrap
- Gentoo

The variables include species, island, bill length, bill depth, flipper length, body mass, sex, and year.

# Python Functions

This program uses the following functions:

- read_data(filename) – Opens and reads the CSV file and returns the information as a list of dictionaries.
- group_body_mass(data) – Groups the body mass measurements by penguin species and skips missing values.
- calculate_average(grouped_data) – Calculates the average body mass for each penguin species.
- write_results(results, filename) – Writes the calculated averages into a new CSV output file.
- main() – Runs the program by calling the other functions in the correct order.

# How to Run the Program

1. Download or clone this GitHub repository.
2. Make sure Python 3 is installed on your computer.
3. Place the penguins.csv dataset in the same folder as the Python program.
4. Open the project folder in Visual Studio Code.
5. Open the terminal and run:
python penguin_average_body_mass.py
6. The program will calculate the average body mass for each species and create a new file named penguin_average_body_mass.csv.

# Results
The program calculates the following average body masses using the dataset:

- Adelie - 3,700.66 grams
- Chinstrap - 3,733.09 grams
- Gentoo - 5,076.02 grams

The results show the average body mass for each of the three penguin species.

## Dataset Source

The penguin dataset was obtained from Kaggle:

[Palmer Archipelago (Antarctica) Penguin Data](https://www.kaggle.com/datasets/larsen0966/penguins)

The dataset contains information about penguin species, island locations, bill measurements, flipper lengths, body mass, sex, and year.

# Project Files
- penguin_average_body_mass.py – Main Python program.
- penguins.csv – Original Kaggle dataset.
- penguin_average_body_mass.csv – Output file containing the calculated averages.
- README.md – Project description and instructions.

# Project Responsibility
This is an individual project. I am responsible for designing, developing, testing, and maintaining the entire program, including all functions and the final output.
