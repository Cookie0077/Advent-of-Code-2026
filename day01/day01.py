from subprocess import check_output

with open("input.txt", "r", encoding="utf-8") as f:
    input = [line.strip() for line in f if line.strip()]

def part1():
    most_ids = [0,0,0]
    final_ids = [0, 0, 0]
    for id in input:
        count = input.count(id)

        for i in range(3):
            if count > most_ids[i] and int(id) not in final_ids:
                most_ids[i] = count
                final_ids[i] = int(id)



    for i in final_ids:
        print(i)
    result =  final_ids[0] * final_ids[1] * final_ids[2]
    print(result)
    return result






def part2():
    least_ids = [10000,100000,10000]
    final_ids = [-1, -1, -1]

    for id in input:
        count = input.count(id)
        if count < max(least_ids) and int(id) not in final_ids:
            idx = least_ids.index(max(least_ids))
            least_ids[idx] = count
            final_ids[idx] = int(id)


    print()
    for c in least_ids:
        print(c)
    print()
    for i in final_ids:
        print(i)

    result = final_ids[0] * final_ids[1] * final_ids[2]
    print(result)
    return result



if __name__ == "__main__":
    #part1()
    part2()
