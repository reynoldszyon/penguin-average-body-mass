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
