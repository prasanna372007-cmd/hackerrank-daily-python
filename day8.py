if __name__ == '__main__':
    n = int(input())
    integer_list = list(map(int, input().split()))

    x = 0x345678
    mult = 1000003
    mask = (1 << 64) - 1

    length = len(integer_list)

    for value in integer_list:
        x = ((x ^ (value & mask)) * mult) & mask
        length -= 1
        mult += 82520 + length + length

    x = (x + 97531) & mask

    if x >= (1 << 63):
        x -= (1 << 64)

    if x == -1:
        x = -2

    print(x)
