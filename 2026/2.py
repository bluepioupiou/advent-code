colors = "roygbv"

if __name__ == '__main__':
    file = open('2.txt', 'r')
    lines = file.readlines()
    position = 0
    total = 0
    for line in lines:
        previous_index = 0
        for char in line:
            print(char)
            index = colors.index(char)
            if index <= previous_index:
                total += 6
            print(f" - index = {index}")
            distance = index - previous_index
            print(f" - distance = {distance}")
            total += distance
            previous_index = index
            print(f" - total = {total}")

    print(total)