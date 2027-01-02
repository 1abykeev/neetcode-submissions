
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        res = len(students)
        cnt = Counter(students) # does below code piece
        # cnt = {}
        # for st in students:
        #     if st in cnt:
        #         cnt[st] += 1
        #     else:
        #         cnt[st] = 1

        for s in sandwiches:
            if s in cnt and cnt[s] > 0:
                res -= 1
                cnt[s] -= 1
            else:
                break

        return res