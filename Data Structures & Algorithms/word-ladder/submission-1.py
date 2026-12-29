class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        dt = defaultdict(list)

        for word in wordList:
            for i in range(len(word)):
                key = word[:i] + "*" + word[i+1:]
                dt[key].append(word)
        
        Q = deque()
        Q.append(beginWord)
        visit = set([beginWord])
        total = 1
        while Q:
            for _ in range(len(Q)):
                w = Q.popleft()
                if w == endWord:
                    return total
                for i in range(len(w)):
                    key = w[:i] + "*" + w[i+1:]
                    if key in dt:
                        for items in dt[key]:
                            if items not in visit:
                                visit.add(items)
                                Q.append(items)
            total += 1
        return 0