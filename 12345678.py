def square_values(start, end):
    even_squares = []
    odd_squares = []
    for num in range(start, end + 1):
        square = num ** 2
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
    print("Even square values:", even_squares)
    print("Odd square values:", odd_squares)
begin = int(input("Enter beginning range: "))
end = int(input("Enter ending range: "))
square_values(begin, end)