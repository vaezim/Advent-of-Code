class Solver:
    def __init__(self, lines):
        self.nums = list(map(int, lines))

    def SolvePart1(self):
        m = {}
        for n in self.nums:
            if n not in m:
                m[n] = 0
            m[n] += 1
        keys = list(m.keys())
        keys.sort(key=lambda x: m[x], reverse=True)
        return keys[0] * keys[1] * keys[2]

    def SolvePart2(self):
        m = {}
        for n in self.nums:
            if n not in m:
                m[n] = 0
            m[n] += 1
        keys = list(m.keys())
        keys.sort(key=lambda x: m[x])
        return keys[0] * keys[1] * keys[2]
