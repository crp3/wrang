"""
Wrang is a prototype CLI for inspecting and wrangling CSV files and other data
"""

import csv
import sys


def main():
    """
    Main function, CLI start
    """
    args = sys.argv[1:]
    filename = args[0]
    col = args[1]
    with open(filename, mode="r", encoding="utf-8") as csv_file:
        csv_reader = csv.reader(csv_file)

        header = next(csv_reader)
        col_indices = [index for index, el in enumerate(header) if el == col]
        if len(col_indices) == 0:
            print("column not found")
            return
        col_index = col_indices[0]

        for row in csv_reader:
            print(row[col_index])


if __name__ == "__main__":
    main()
