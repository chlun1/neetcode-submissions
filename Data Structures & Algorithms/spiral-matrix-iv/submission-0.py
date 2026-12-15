class Solution:
    def spiralMatrix(self, m: int, n: int, head: Optional[ListNode]) -> List[List[int]]:
        mat = [[-1] * n for _ in range(m)]
        l, r, t, b = 0, n - 1, 0, m - 1
        curr = head
        
        while curr:
            for x in range(l, r + 1):
                mat[t][x] = curr.val
                curr = curr.next
                
                if not curr:
                    return mat

            for x in range(t + 1, b + 1):
                mat[x][r] = curr.val
                curr = curr.next

                if not curr:
                    return mat

            if t < b:
                for x in range(r - 1, l - 1, -1):
                    mat[b][x] = curr.val
                    curr = curr.next

                    if not curr:
                        return mat

            if l < r:
                for x in range(b - 1, t, -1):
                    mat[x][l] = curr.val
                    curr = curr.next

                    if not curr:
                        return mat

            l += 1
            r -= 1
            t += 1
            b -= 1

        return mat
