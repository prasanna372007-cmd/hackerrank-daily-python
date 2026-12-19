if __name__ == '__main__':
    records = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        records.append([name, score])

    second_lowest = sorted(set(score for name, score in records))[1]
    runner_up_names = sorted(
        name for name, score in records if score == second_lowest
    )

    for name in runner_up_names:
        print(name)
