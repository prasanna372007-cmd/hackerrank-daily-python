if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    unique_scores = sorted(set(arr)) #convert the map to a set to remove duplicates scores
    print(unique_scores[-2]) #print the second-to-last element (the runner-up)
