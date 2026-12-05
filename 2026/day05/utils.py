class Solver:
    def __init__(self, lines):
        self.buttons = list(map(lambda x: x.strip("[]"), lines[0].split()))

    def SolvePart1(self):
        S = set()
        for i in range(len(self.buttons)):
            screen1 = self._PressButton(0, self.buttons[i])
            S.add(screen1)
            for j in range(len(self.buttons)):
                screen2 = self._PressButton(screen1, self.buttons[j])
                S.add(screen2)
                for k in range(len(self.buttons)):
                    screen3 = self._PressButton(screen2, self.buttons[k])
                    S.add(screen3)
        return sum(S)

    def SolvePart2(self):
        """
        Recursive solution fills up the stack (which can get
            as long as 30_000) and python aborts the program.
        This is the Iterative solution.
        """
        all_nums = set()
        screen_button_set = set()
        screen_stack = [0]
        while len(screen_stack):
            button_pressed = False
            for button_index, b in enumerate(self.buttons):
                # Check if (screen_stack[-1], button_index) combination has happened before
                hash = self._ScreenButtonHash(screen_stack[-1], button_index)
                if hash in screen_button_set:
                    continue
                screen_button_set.add(hash)
                # Press the button
                new_screen = self._PressButton(screen_stack[-1], b)
                if len(str(new_screen)) > 4:
                    new_screen = screen_stack[-1]
                button_pressed = True
                screen_stack.append(new_screen)
                all_nums.add(new_screen)
            if not button_pressed:
                screen_stack.pop()
        return sum(all_nums)

    def _PressButton(self, screen, button):
        if button[0] == '*':
            return screen * int(button[1:])
        if button[0] == '/':
            return screen // int(button[1:])
        if "->" in button:
            d1, d2 = button[:button.index('-')], button[button.index('>')+1:]
            return int(str(screen).replace(d1, d2))
        if button == "oct":
            return int(oct(screen)[2:])
        if button == "bksp":
            return screen // 10
        return int(str(screen) + button)

    def _ScreenButtonHash(self, screen, button_index):
        return (button_index << 20) + screen
