
if __name__ == '__main__':
    file = open('1.txt', 'r')
    lines = file.readlines()

    occurences = {}
    for line in lines:
        line = int(line)
        if line not in occurences:
            occurences[line] = 0
        occurences[line] += 1
    desc = {k: v for k, v in sorted(occurences.items(), key=lambda item: item[1], reverse = True)}
    print(list(desc)[0] * list(desc)[1] * list(desc)[2])
