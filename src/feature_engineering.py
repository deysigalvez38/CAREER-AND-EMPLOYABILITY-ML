def create_career_choice(math, reading, writing):
    career = []
    for m, r, w in zip(math, reading, writing):
        if m > 70 and m > r and m > w:
            career.append("STEM")
        elif r + w > m * 2:
            career.append("Humanities")
        else:
            career.append("Business_Social")
    return career
