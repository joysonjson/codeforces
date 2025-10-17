n = input("Enter some numbers: ")
solvedAnswers = 0

for _ in range(int(n)):
    user_input = input("Enter integers separated by spaces -> ")
    integer_list = list(map(int, user_input.split()))

    if sum(integer_list) > 1:
        solvedAnswers += 1

print(solvedAnswers)