def solution(genres, plays):
    album = {}
    for i, (g, p) in enumerate(zip(genres, plays)):
        if g not in album:
            album[g] = [(p, i)]
        else:
            album[g].append((p, i))

    sorted_genres = sorted(album.keys(), key=lambda g: sum(p for p, _ in album[g]), reverse=True)

    answer = []
    for g in sorted_genres:
        album[g].sort(key=lambda x: (-x[0], x[1]))
        answer.extend([i for p, i in album[g][:2]])

    return answer