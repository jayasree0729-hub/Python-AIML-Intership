def analyze_marks(marks):
    if not marks:
        return None, None, None
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    return average, highest, lowest


if __name__ == "__main__":
    sample_marks = [78, 85, 92, 64, 88]
    avg, high, low = analyze_marks(sample_marks)
    print(f"Marks: {sample_marks}")
    print(f"Average: {avg:.2f}")
    print(f"Highest: {high}")
    print(f"Lowest: {low}")