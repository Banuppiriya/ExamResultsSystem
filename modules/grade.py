def get_grade(mark):
    if 75 <= mark <= 100:
        return 'A'
    elif 65 <= mark <= 74:
        return 'B'
    elif 50 <= mark <= 64:
        return 'C'
    else:
        return 'F'
