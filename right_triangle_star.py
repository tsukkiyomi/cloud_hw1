def print_right_triangle(n):
    for i in range(1, n + 1):
        print("*" * i)

if __name__ == "__main__":
    rows = 10  
    print_right_triangle(rows)