class Solution:
    def winnerOfGame(self, colors: str) -> bool:
        a_moves = 0
        b_moves = 0

        l = 1

        for i in range(1, len(colors)):
            if colors[i] == colors[i - 1]:
                l += 1
            else:
                l = 1

            if colors[i] == "A":
                a_moves += l >= 3
            else:
                b_moves += l >= 3

        return a_moves > b_moves
        