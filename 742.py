with open('input.txt', 'w') as f_create:
    f_create.write('20000101')
def get_happy_number(n):
    while n > 9:
        n = sum(int(digit) for digit in str(n))
    return n
with open('input.txt', 'r') as f_in:
    date_str = f_in.read().strip()
first_sum = sum(int(digit) for digit in date_str)
result = get_happy_number(first_sum)
with open('output.txt', 'w') as f_out:
    f_out.write(str(result))
print("Файли створено та оброблено. Перевірте файл output.txt")

