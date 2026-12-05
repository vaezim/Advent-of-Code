class Solver:
    def __init__(self, lines):
        self.full_barcode = ""
        for l in lines:
            self.full_barcode += l
        self.full_barcode = list(self.full_barcode)
        self.lines = list(map(list, lines))
        self.colors = {'r', 'o', 'y', 'g', 'b', 'v'}

    def SolvePart1(self):
        S = 0
        for line in self.lines:
            for seq_len in range(1, len(line)+1):
                if self._IsPossible(line, seq_len):
                    S += seq_len
                    break
        return S

    def SolvePart2(self):
        for seq_len in range(1, len(self.full_barcode)+1):
            if self._IsPossible(self.full_barcode, seq_len):
                return seq_len

    def _IsPossible(self, line: list[str], seq_len: int) -> bool:
        line.extend(["?"] * (seq_len - (len(line) % seq_len)))
        assert len(line) % seq_len == 0
        instruction = line[:seq_len]
        for i in range(seq_len, len(line), seq_len):
            substr = line[i:i+seq_len]
            for j in range(seq_len):
                if substr[j] == '?':
                    continue
                if instruction[j] == '?':
                    instruction[j] = substr[j]
                elif instruction[j] != substr[j]:
                    return False
        return True
