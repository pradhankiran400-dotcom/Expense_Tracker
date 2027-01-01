def calculate_average_expense(expenses):

    total = sum(expenses)

    average = total / len(expenses)

    return average

def get_highest_expense(expenses):

    highest = max(expenses)

    return highest