from collections import deque

no = deque([10, 20, 30])

no.append(40)  # Add an element to the right end
no.appendleft(5)  # Add an element to the left end

print(no)  # Output: deque([5, 10, 20, 30, 40])