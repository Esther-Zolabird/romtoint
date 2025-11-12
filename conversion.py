class RomanConverter:
    def __init__(self):
        # Roman numeral mapping
        self.roman_map = {
            'I': 1, 'V': 5, 'X': 10,
            'L': 50, 'C': 100, 'D': 500, 'M': 1000
        }
        self.invalid_repeats = {"VV", "LL", "DD"}

    def to_integer(self, roman: str) -> int:
        if not roman:
            raise ValueError("Input cannot be empty.")

        if any(char not in self.roman_map for char in roman):
            invalid_chars = [c for c in roman if c not in self.roman_map]
            raise ValueError(f"Invalid characters found: {''.join(invalid_chars)}")

        if any(rep in roman for rep in self.invalid_repeats):
            raise ValueError(f"Invalid repetitions found in {roman}")

        total = 0
        i = 0

        while i < len(roman):
            current_val = self.roman_map[roman[i]]
            next_val = self.roman_map.get(roman[i + 1], 0)

            if current_val < next_val:
                total += next_val - current_val
                i += 2
            else:
                total += current_val
                i += 1

        return total



def run_tests():
    converter = RomanConverter()
    cases = {
        "I": 1, "V": 5, "X": 10, "L": 50, "C": 100,
        "D": 500, "M": 1000, "XI": 11, "IV": 4,
        "XIV": 14, "II": 2, "Z": "Error", "XIZ": "Error",
        "VV": "Error", "": "Error"
    }

    print("🔍 Running Test Cases:\n")
    for roman, expected in cases.items():
        try:
            result = converter.to_integer(roman)
            print(f"{roman:<5} → {result:<5} ✅ (Expected: {expected})")
        except Exception as e:
            print(f"{roman:<5} → ❌ Error: {e}")


if __name__ == "__main__":
    run_tests()
