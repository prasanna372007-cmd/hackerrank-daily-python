if __name__ == '__main__':
    N = int(input())
    my_list = []
    for _ in range(N):
        command_line = input().split()
        cmd = command_line[0]
        if cmd == "insert":
            index = int(command_line[1])
            value = int(command_line[2])
            my_list.insert(index,value)
        elif cmd == "print":
            print(my_list)
        elif cmd == "remove":
            value = int(command_line[1])
            my_list.remove(value)
        elif cmd == "append":
            value = int(command_line[1])
            my_list.append(value)
        elif cmd == "sort":
            my_list.sort()
        elif cmd == "pop":
            my_list.pop()
        elif cmd == "reverse":
            my_list.reverse()
