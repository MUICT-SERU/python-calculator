class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        result = 0
        for _ in range(abs(b)):
            result = self.add(result, a)
        return result if b >= 0 else -result

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        sign = -1 if (a < 0) ^ (b < 0) else 1
        a, b = abs(a), abs(b)
        result = 0
        while a >= b:
            a = self.subtract(a, b)
            result += 1
        return result * sign

    def modulo(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Modulo by zero")
        sign = -1 if a < 0 else 1
        a, b = abs(a), abs(b)
        while a >= b:
            a = self.subtract(a, b)
        return a * sign

    def power(self, a, b):
        if b == 0:
            return 1
        if b < 0:
            return 1 / self.power(a, -b)
        result = 1
        for _ in range(b):
            result = self.multiply(result, a)
        return result

if __name__ == "__main__":
    calc = Calculator()
    print("This is a simple calculator class!")
    print("Example: addition: ", calc.add(1, 2))
    print("Example: subtraction: ", calc.subtract(4, 2))
    print("Example: multiplication: ", calc.multiply(2, 3))
    print("Example: division: ", calc.divide(10, 2))
    print("Example: modulo: ", calc.modulo(10, 3))
    print("Example: power: ", calc.power(2, 3))
