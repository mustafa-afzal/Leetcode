class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        stack = []
        cars = list(zip(position, speed))
        cars.sort(reverse=True)
        carFleets = 0
        for i in range(len(cars)):
            jumps = (target - cars[i][0]) / cars[i][1]
            if stack and jumps <= stack[-1][1]:
                continue
            else:
                stack.append((i, jumps))
                carFleets += 1
            
        return carFleets