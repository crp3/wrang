import csv
import sys

def main():
    args = sys.argv[1:]
    filename = args[0]
    column = args[1]
    with open(filename, mode='r') as csv_file:
        csv_reader = csv.reader(csv_file)

        header = next(csv_reader)
        col_indices = [
                index for index, elem in enumerate(header)
                if elem == column
        ]
        if len(col_indices) == 0:
            print('column not found')
            return
        col_index = col_indices[0]

        for row in csv_reader:
            print(row[col_index])
    


if __name__ == "__main__":
    main()
