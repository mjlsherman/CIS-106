# CIS106 Final Project - Personal Expense Tracker
# This program manages expenses and exports a spending report.

import math


def menu():
    """Display the menu and return the user's choice."""
    print('\n===== PERSONAL EXPENSE TRACKER =====')
    print('1. Add an expense')
    print('2. Delete an expense')
    print('3. View all expenses')
    print('4. View financial summary')
    print('5. Save expenses to file')
    print('6. Exit')
    return input('Enter your choice: ')


def add_expense(expenses):
    """Collect and validate information for a new expense."""
    name = input('Enter expense name: ').strip()
    category = input('Enter category: ').strip().title()

    if not name or not category:
        print('Name and category cannot be empty.')
        return

    try:
        amount = float(input('Enter expense amount: $'))

        if not math.isfinite(amount) or amount <= 0:
            print('Enter a positive, finite amount.')
            return

    except ValueError:
        print('Invalid amount. Enter a number.')
        return

    expenses.append([name, category, amount])
    print('Expense added successfully!')


def view_expenses(expenses):
    """Display all expenses with their item numbers."""
    if not expenses:
        print('No expenses to display.')
        return

    print('\n--- CURRENT EXPENSES ---')

    for index, expense in enumerate(expenses, 1):
        print(f'{index}. {expense[0]} | {expense[1]} | ${expense[2]:.2f}')


def delete_expense(expenses):
    """Remove an expense selected by its item number."""
    if not expenses:
        print('No expenses to delete.')
        return

    view_expenses(expenses)

    try:
        number = int(input('Enter expense number to delete: '))

        if 1 <= number <= len(expenses):
            expenses.pop(number - 1)
            print('Expense deleted successfully!')
        else:
            print('Invalid expense number.')

    except ValueError:
        print('Please enter a whole number.')


def financial_summary(expenses):
    """Calculate total, average, and category spending."""
    if not expenses:
        return 'No expenses recorded.'

    total = 0
    categories = {}

    for expense in expenses:
        category = expense[1]
        amount = expense[2]
        total += amount

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    summary = f'Total expenses: ${total:.2f}\n'
    summary += f'Average expense: ${total / len(expenses):.2f}\n'
    summary += '\nSpending by category:\n'

    for category in categories:
        summary += f'{category}: ${categories[category]:.2f}\n'

    return summary


def save_expenses(expenses):
    """Write the expense list and financial summary to a text file."""
    try:
        with open('expenses.txt', 'w', encoding='utf-8') as file:
            file.write('PERSONAL EXPENSE REPORT\n\n')

            for expense in expenses:
                file.write(f'{expense[0]} | {expense[1]} | ${expense[2]:.2f}\n')

            file.write('\n' + financial_summary(expenses))

        print('Report saved to expenses.txt successfully!')

    except OSError:
        print('Unable to save the report.')


def main():
    """Initialize the expense list and run the application."""
    expenses = []

    while True:
        choice = menu()

        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            delete_expense(expenses)
        elif choice == '3':
            view_expenses(expenses)
        elif choice == '4':
            print(financial_summary(expenses))
        elif choice == '5':
            save_expenses(expenses)
        elif choice == '6':
            print('Thank you for using the Personal Expense Tracker!')
            break
        else:
            print('Invalid choice. Please try again.')


if __name__ == '__main__':
    main()
