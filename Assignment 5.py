def insertion_sort(float_list):
    for i in range(1, len(float_list)):
        key = float_list[i]
        j = i - 1
        while j >= 0 and key < float_list[j]:
            float_list[j + 1] = float_list[j]
            j -= 1
        float_list[j + 1] = key


file = open("floats.txt", "r")
float_str_list = file.read().split()
file.close()
float_list = [float(num) for num in float_str_list]

insertion_sort(float_list)
print (float_list)

with open("sorted_floats.txt", "w") as file:
    for number in float_list:
        file.write(str(number) + "\n")
