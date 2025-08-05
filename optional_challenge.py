# 1 - analyze sales data from a CSV file
def analyze_sales(csv_file_path):
    with open(csv_file_path, 'r') as file:
        lines = file.readlines()

    total = 0.0
    count = 0
    max_sale = 0.0

    for line in lines[1:]:  # Skip header
        parts = line.strip().split(',')
        if len(parts) < 3:
            continue  # Skip invalid lines
        try:
            amount = float(parts[2])
        except ValueError:
            continue  # Skip lines with invalid number

        total += amount
        count += 1
        if amount > max_sale:
            max_sale = amount

    average = total / count if count > 0 else 0.0

    return total, average, max_sale


if __name__ == '__main__':
    total_sales, average_sale, max_single_sale = analyze_sales("sales.csv")
    print(f"Total sales: {total_sales:.2f}")
    print(f"Average sale: {average_sale:.2f}")
    print(f"Highest single sale: {max_single_sale:.2f}")
