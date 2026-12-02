
pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
with open("input.txt", "r", encoding="utf-8") as f:
  input = [line.strip() for line in f if line.strip()]

instructions = input[0]



def part1():
    #instructions= ("vvvvvv")
    distance = 0
    idx = 0
    if instructions[0] == pattern[0]:
        idx += 1
        distance +=1

    for inst in instructions:
        while pattern[idx%len(pattern)] != inst:
            idx += 1
            distance +=1


        idx += 1
        distance += 1



    distance -=1
    print(distance)
    return distance


def part2():
    #instructions= ("rybryb")
    best_instructions = ["r","v","b","g","y","o"]
    rearanged_instructions = ""

    for binst in best_instructions:
        count= instructions.count(binst)
        if binst not in rearanged_instructions:
            for i in range(count):
                rearanged_instructions += binst
    print(rearanged_instructions)

    distance = 0
    idx = 0
    if rearanged_instructions[0] == pattern[0]:
        idx += 1
        distance += 1

    for inst in rearanged_instructions:
        while pattern[idx % len(pattern)] != inst:
            idx += 1
            distance += 1

        idx += 1
        distance += 1

    distance -= 1
    print(distance)
    return distance

if __name__ == '__main__':
    #part1()
    part2()




