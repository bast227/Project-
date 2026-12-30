import math

class Qubit:
    def __init__(self, alpha, beta):
        norm = math.hypot(alpha, beta)
        if norm == 0:
            raise ValueError("alpha and beta cannot both be 0")
        self.alpha = alpha / norm
        self.beta = beta / norm

    def probabilities(self):
        return self.alpha**2, self.beta**2

    def collapse(self, result):
        if result not in (0, 1):
            raise ValueError("result must be 0 or 1")
        if self.probabilities()[result] == 0:
            raise ValueError("that outcome is impossible")
        self.alpha, self.beta = (1, 0) if result == 0 else (0, 1)


q = Qubit(1, math.sqrt(3))
p0, p1 = q.probabilities()
print(f"Before: P(0) = {p0:.2f}, P(1) = {p1:.2f}")

for result in (0, 1):
    q = Qubit(1, math.sqrt(3))
    q.collapse(result)
    p0, p1 = q.probabilities()
    print(f"If we measure {result}: P(0) = {p0:.2f}, P(1) = {p1:.2f}")
