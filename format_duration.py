def format_duration(seconds: float) -> str:
    if seconds < 0:
        raise ValueError("Seconds cannot be negative.")
    if seconds < 1:
        return f"{seconds * 1000:.2f} ms"
    if seconds < 60:
        return f"{seconds:.2f} sec"
    if seconds < 3600:
        return f"{seconds / 60:.2f} min"
    if seconds < 86400:
        return f"{seconds / 3600:.2f} hr"
    if seconds < 31536000:
        return f"{seconds / 86400:.2f} days"
    return f"{seconds / 31536000:.2f} years"


def estimate_time(length: int, charset: int, guesses_per_sec: float) -> str:
    if length <= 0 or charset <= 0 or guesses_per_sec <= 0:
        raise ValueError("Values must be greater than 0.")
    total_combos = charset ** length
    return format_duration(total_combos / guesses_per_sec)


def backoff_delay(attempts: int, base: float = 1.0, max_delay: float = 60.0) -> float:
    if attempts <= 0:
        return 0.0
    delay = base * (2 ** (attempts - 1))
    return min(delay, max_delay)


def get_positive_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if value > 0:
                return value
            print("0 se bada number daalein.")
        except ValueError:
            print("Invalid number—sirf integer daalein.")


def get_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt).strip())
            if value > 0:
                return value
            print("0 se bada number daalein.")
        except ValueError:
            print("Invalid number—valid number daalein.")


if __name__ == "__main__":
    length = get_positive_int("Password length daalein (e.g. 8): ")
    charset = get_positive_int("Charset size daalein (e.g. 72): ")
    guesses_per_sec = get_positive_float("Guesses per second daalein (e.g. 1000000): ")

    print("\nEstimated time:", estimate_time(length, charset, guesses_per_sec))

    attempts = get_positive_int("Failed attempts kitne hue (e.g. 5)? ")
    print("Next backoff delay (sec):", backoff_delay(attempts))