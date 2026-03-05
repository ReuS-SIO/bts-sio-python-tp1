def sort_input():
    numbers=[]
    for i in range(5):
        numbers.append(float(input(f"Entrez le nombre à trier n°{i+1}: ")))
    numbers.sort()
    print(numbers)

sort_input()