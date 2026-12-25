class Solution(object):
    def flipLights(self, n, presses):
        n = min(n, 6)
        states = {(1 << n) - 1}

        buttons = [
            (1 << n) - 1,
            sum(1 << i for i in range(1, n, 2)),
            sum(1 << i for i in range(0, n, 2)),
            sum(1 << i for i in range(0, n, 3))
        ]

        for _ in range(presses):
            states = {
                state ^ button
                for state in states
                for button in buttons
            }

        return len(states)
