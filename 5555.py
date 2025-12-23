result = []

def divider(a, b):
    if a < b:
        raise ValueError("a < b")
    if b > 100:
        raise IndexError("b > 100")
    return a / b


data = {
    10: 2,
    2: 5,
    "123": 4,
    18: 0,
    8: 4
}

for key in data:
    try:
        res = divider(key, data[key])
        result.append(res)

    except ValueError as e:
        print(f"ValueError: {e}")

    except IndexError as e:
        print(f"IndexError: {e}")

    except ZeroDivisionError as e:
        print(f"ZeroDivisionError: {e}")

    except TypeError as e:
        print(f"TypeError: {e}")

    except Exception as e:
        print(f"Unknown error: {e}")

print("Result:", result)
