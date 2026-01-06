import itertools
input_str = input("Введіть рядок для кодування: ")

result = []

for char, group in itertools.groupby(input_str):
    count = len(list(group))
    
    if count > 1:
        result.append(str(count) + char)
    else:
        result.append(char)

output_str = "".join(result)
print("Результат:", output_str)