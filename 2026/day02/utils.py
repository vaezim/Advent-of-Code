class Solver:
    def __init__(self, lines):
        self.program = lines[0]
        self.pattern = "roygbv"

    def SolvePart1(self):
        pos = 'r'
        distance = 0
        for dst in self.program:
            distance += self._Distance(pos, dst)
            pos = dst
        return distance

    def SolvePart2(self):
        unvisited = set(self.pattern)
        unvisited.remove('r')
        char_count = {}
        for c in self.pattern:
            char_count[c] = self.program.count(c)
            if char_count[c] == 0:
                unvisited.remove(c)

        pos = 'r'
        L = len(self.pattern)
        max_distance = L * char_count['r']
        while len(unvisited):
            longer_dist, longer_c = 0, None
            for c in unvisited:
                d = self._Distance(pos, c)
                if d > longer_dist:
                    longer_dist = d
                    longer_c = c
            pos = longer_c
            unvisited.remove(longer_c)
            max_distance += longer_dist + (char_count[longer_c] - 1) * L
        return max_distance

    def _Distance(self, pos: chr, dst: chr):
        pos = self.pattern.index(pos)
        dst = self.pattern.index(dst)
        if dst == pos:
            distance = len(self.pattern)
        elif dst > pos:
            distance = (dst - pos)
        else:
            distance = (dst - pos) % len(self.pattern)
        return distance
