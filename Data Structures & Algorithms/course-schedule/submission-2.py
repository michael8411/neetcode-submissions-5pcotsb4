from collections import defaultdict, deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        unlocks = defaultdict(list)
        preReqs = [0] * numCourses
        

        for course, prereq in prerequisites:
            unlocks[prereq].append(course)
            preReqs[course] += 1  
        print(unlocks)
        ready = deque()
        for course in range(numCourses):
            if preReqs[course] == 0:
                ready.append(course)
        taken = 0
        while ready:
            current = ready.popleft()  
            taken += 1

            for next_course in unlocks[current]:
                preReqs[next_course] -= 1
                if preReqs[next_course] == 0:
                    ready.append(next_course)
        return taken == numCourses