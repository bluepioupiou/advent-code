colors = "roygbv"
distance_colors = "rvbgyo"

if __name__ == '__main__':
    file = open('2.txt', 'r')
    lines = file.readlines()
    position = 0
    total = 0
    for line in lines:
        previous_index = 0
        new_line = ""
        for color in distance_colors:
            number_of_color = line.count(color)
            print(f" - number of {color} = {number_of_color}")
            new_line += color*number_of_color
        print(f" - new_line = {new_line}")
        line = new_line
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