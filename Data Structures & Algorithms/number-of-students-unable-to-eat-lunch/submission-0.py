class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        count_0 = students.count(0)
        count_1 = students.count(1)

        while students and sandwiches: # while there are vals in both student and sandwiches
            if students[0] == sandwiches[0]: # if the 0 index (first value) from each list match
                if students[0] == 0: # if the value in index 0 mathces the val of 0
                    count_0 -= 1 # remove a student from the list
                else:
                    count_1 -= 1 
                students.pop(0)
                sandwiches.pop(0)

            elif students[0] != sandwiches[0]:
                students.append(students.pop(0))

            if not sandwiches:
                break
            if sandwiches[0] == 0 and count_0 == 0:
                break
            if sandwiches[0] == 1 and count_1 == 0:
                break

        return len(students)
