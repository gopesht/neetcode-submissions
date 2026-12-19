class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = list(zip(position, speed))
        pairs.sort(key=lambda p:p[0])
        sorted_position = [p[0] for p in pairs]
        sorted_speed = [s[1] for s in pairs]
        stack = []

        for i in range(len(sorted_position) - 1, -1 , -1):
            distance_remaining = target - sorted_position[i]
            time_required = distance_remaining / sorted_speed[i]
            if stack:
                top = stack[-1]
                if top < time_required:
                    stack.append(time_required)
            else:
                stack.append(time_required)

        return len(stack)
        
        