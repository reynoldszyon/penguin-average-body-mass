# Penguin Average Body Mass Analysis
# Reserach Quesiton:
# What is the average body mass (grams) of each penguin species?

import csv

def read_data(filename):
  """
  Read the penguin dataset from a csv file.
  Return the data as a list of dictionaries.
  """
  with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

  return data 

def group_body_mass(data):
  """
  Group body mass mearsurements by penguin species.
  Skip rows with missing body mass values.
  """
  species_masses = {}
  
  for row in data:
      species = row["species"]
      body_mass = row["body_mass_g"]

      # Skip missing body mass values.
      if body_mass is None or body_mass.strip().upper() in ("", "NA", "N/A"):
          continue
      
      mass = float(body_mass)

      # Create a list for each species if it does not exist.
      if species not in species_masses:
         species_masses[species] = []
        
      # Add the body mass to the correct species.
      species_masses[species].append(mass)
    
  return species_masses

def calculate_average(grouped_data):
  """
  Calculate the average body mass for each penguin species.
  Return a dictionary containing the averages.
  """
  averages = {}
  
  for species, masses in grouped_data.items():
      if len(masses) > 0:
          average = sum(masses) / len(masses)
          averages[species] = average
        
  return averages

def write_results(results, filename):
  """
  Write the average body mass results to a new CSV file.
  """
  with open(filename, "w", newline="", encoding="utf-8") as file:
      writer = csv.writer(file)

      # Write the column headings.
      writer.writerow(["species", "average_body_mass_g"])

      # Write each species and its average.
      for species, average in results.items():
          writer.writerow([species, round(average, 2)])

def main():
  """
  Run the complete penguin body mass analysis.
  """
  input_filename = "penguins.csv"
  output_filename = "penguin_average_body_mass.csv"
  
  # Step 1: Read the dataset.
  penguins = read_data(input_filename)

  # Step 2: Group body mass measurements by species.
  grouped_masses = group_body_mass(penguins)

  # Step 3: Calculate the average body mass.
  averages = calculate_average(grouped_masses)

  # Step 4: Save the results to a CSV file.
  write_results(averages, output_filename)

  # Step 5: Display the results.
  print("Average body mass by penguin species:")
  print("--------------------------------------")

  for species, average in averages.items():
      print(f"{species}: {average:.2f} grams")

  print("--------------------------------------")
  print(f"Results saved to {output_filename}")

# Start the program
if __name__ == "__main__":
    main()
