import pandas as pd
import numpy as np
from datetime import datetime
import os

class ExpenseTracker:
    """A simple expense tracker using Pandas and NumPy"""
    
    def __init__(self, filename='expenses.csv'):
        """Initialize the expense tracker with a CSV file"""
        self.filename = filename
        self.expenses_df = self.load_expenses()
    
    def load_expenses(self):
        """Load expenses from CSV file, create if doesn't exist"""
        if os.path.exists(self.filename):
            df = pd.read_csv(self.filename)
            df['Date'] = pd.to_datetime(df['Date'])
            return df
        else:
            # Create empty DataFrame with required columns
            return pd.DataFrame(columns=['Date', 'Category', 'Description', 'Amount'])
    
    def add_expense(self, date, category, description, amount):
        """Add a new expense to the tracker"""
        if amount <= 0:
            print("Error: Amount must be greater than 0")
            return False
        
        new_expense = {
            'Date': pd.to_datetime(date),
            'Category': category,
            'Description': description,
            'Amount': float(amount)
        }
        
        self.expenses_df = pd.concat(
            [self.expenses_df, pd.DataFrame([new_expense])],
            ignore_index=True
        )
        self.save_expenses()
        print(f"✓ Expense added: {category} - ${amount:.2f}")
        return True
    
    def save_expenses(self):
        """Save expenses to CSV file"""
        self.expenses_df.to_csv(self.filename, index=False)
    
    def view_all_expenses(self):
        """Display all expenses"""
        if len(self.expenses_df) == 0:
            print("No expenses recorded yet.")
            return
        
        print("\n" + "="*80)
        print("ALL EXPENSES")
        print("="*80)
        display_df = self.expenses_df.copy()
        display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
        display_df['Amount'] = display_df['Amount'].apply(lambda x: f"${x:.2f}")
        print(display_df.to_string(index=False))
        print("="*80 + "\n")
    
    def view_expenses_by_date(self, start_date=None, end_date=None):
        """View expenses within a date range"""
        if len(self.expenses_df) == 0:
            print("No expenses recorded yet.")
            return
        
        if start_date:
            start_date = pd.to_datetime(start_date)
        if end_date:
            end_date = pd.to_datetime(end_date)
        
        filtered_df = self.expenses_df.copy()
        
        if start_date:
            filtered_df = filtered_df[filtered_df['Date'] >= start_date]
        if end_date:
            filtered_df = filtered_df[filtered_df['Date'] <= end_date]
        
        if len(filtered_df) == 0:
            print(f"No expenses found between {start_date} and {end_date}")
            return
        
        print("\n" + "="*80)
        print(f"EXPENSES FROM {start_date.date() if start_date else 'Start'} TO {end_date.date() if end_date else 'End'}")
        print("="*80)
        display_df = filtered_df.copy()
        display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
        display_df['Amount'] = display_df['Amount'].apply(lambda x: f"${x:.2f}")
        print(display_df.to_string(index=False))
        print("="*80 + "\n")
    
    def view_expenses_by_category(self):
        """View expenses grouped by category with summaries"""
        if len(self.expenses_df) == 0:
            print("No expenses recorded yet.")
            return
        
        print("\n" + "="*80)
        print("EXPENSES BY CATEGORY")
        print("="*80)
        
        category_summary = self.expenses_df.groupby('Category')['Amount'].agg(['sum', 'count', 'mean'])
        category_summary.columns = ['Total', 'Count', 'Average']
        category_summary['Total'] = category_summary['Total'].apply(lambda x: f"${x:.2f}")
        category_summary['Average'] = category_summary['Average'].apply(lambda x: f"${x:.2f}")
        
        print(category_summary)
        print("="*80 + "\n")
    
    def get_daily_summary(self, date):
        """Get summary of expenses for a specific day"""
        date = pd.to_datetime(date)
        daily_expenses = self.expenses_df[
            self.expenses_df['Date'].dt.date == date.date()
        ]
        
        if len(daily_expenses) == 0:
            print(f"No expenses recorded for {date.date()}")
            return
        
        print("\n" + "="*80)
        print(f"DAILY SUMMARY - {date.date()}")
        print("="*80)
        display_df = daily_expenses.copy()
        display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
        display_df['Amount'] = display_df['Amount'].apply(lambda x: f"${x:.2f}")
        print(display_df.to_string(index=False))
        
        total = daily_expenses['Amount'].sum()
        count = len(daily_expenses)
        average = daily_expenses['Amount'].mean()
        
        print("-"*80)
        print(f"Total Spent: ${total:.2f} | Number of Transactions: {count} | Average: ${average:.2f}")
        print("="*80 + "\n")
    
    def get_monthly_summary(self, year, month):
        """Get summary of expenses for a specific month"""
        monthly_expenses = self.expenses_df[
            (self.expenses_df['Date'].dt.year == year) &
            (self.expenses_df['Date'].dt.month == month)
        ]
        
        if len(monthly_expenses) == 0:
            print(f"No expenses recorded for {year}-{month:02d}")
            return
        
        print("\n" + "="*80)
        print(f"MONTHLY SUMMARY - {year}-{month:02d}")
        print("="*80)
        
        total = monthly_expenses['Amount'].sum()
        count = len(monthly_expenses)
        average = monthly_expenses['Amount'].mean()
        max_expense = monthly_expenses['Amount'].max()
        min_expense = monthly_expenses['Amount'].min()
        
        print(f"Total Spent: ${total:.2f}")
        print(f"Number of Transactions: {count}")
        print(f"Average per Transaction: ${average:.2f}")
        print(f"Highest Expense: ${max_expense:.2f}")
        print(f"Lowest Expense: ${min_expense:.2f}")
        
        # Category breakdown
        print("\nCategory Breakdown:")
        category_total = monthly_expenses.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        for category, amount in category_total.items():
            print(f"  {category}: ${amount:.2f}")
        
        print("="*80 + "\n")
    
    def get_statistics(self):
        """Get overall statistics"""
        if len(self.expenses_df) == 0:
            print("No expenses recorded yet.")
            return
        
        print("\n" + "="*80)
        print("STATISTICS")
        print("="*80)
        
        total = self.expenses_df['Amount'].sum()
        count = len(self.expenses_df)
        average = self.expenses_df['Amount'].mean()
        max_expense = self.expenses_df['Amount'].max()
        min_expense = self.expenses_df['Amount'].min()
        std_dev = self.expenses_df['Amount'].std()
        
        print(f"Total Expenses: ${total:.2f}")
        print(f"Number of Transactions: {count}")
        print(f"Average per Transaction: ${average:.2f}")
        print(f"Highest Expense: ${max_expense:.2f}")
        print(f"Lowest Expense: ${min_expense:.2f}")
        print(f"Standard Deviation: ${std_dev:.2f}")
        print("="*80 + "\n")
    
    def delete_expense(self, index):
        """Delete an expense by index"""
        if index < 0 or index >= len(self.expenses_df):
            print("Invalid index")
            return False
        
        deleted = self.expenses_df.iloc[index]
        self.expenses_df = self.expenses_df.drop(index).reset_index(drop=True)
        self.save_expenses()
        print(f"✓ Expense deleted: {deleted['Category']} - ${deleted['Amount']:.2f}")
        return True
    
    def edit_expense(self, index, category=None, description=None, amount=None):
        """Edit an existing expense"""
        if index < 0 or index >= len(self.expenses_df):
            print("Invalid index")
            return False
        
        if category:
            self.expenses_df.at[index, 'Category'] = category
        if description:
            self.expenses_df.at[index, 'Description'] = description
        if amount and amount > 0:
            self.expenses_df.at[index, 'Amount'] = float(amount)
        
        self.save_expenses()
        print("✓ Expense updated")
        return True


def main():
    """Main function with menu-driven interface"""
    tracker = ExpenseTracker()
    
    while True:
        print("\n" + "="*80)
        print("DAILY EXPENSE TRACKER")
        print("="*80)
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Expenses by Date Range")
        print("4. View Expenses by Category")
        print("5. Daily Summary")
        print("6. Monthly Summary")
        print("7. Statistics")
        print("8. Edit Expense")
        print("9. Delete Expense")
        print("10. Exit")
        print("="*80)
        
        choice = input("Enter your choice (1-10): ").strip()
        
        if choice == '1':
            date = input("Enter date (YYYY-MM-DD) [default: today]: ").strip() or str(datetime.today().date())
            category = input("Enter category (e.g., Food, Transport, Entertainment): ").strip()
            description = input("Enter description: ").strip()
            try:
                amount = float(input("Enter amount: ").strip())
                tracker.add_expense(date, category, description, amount)
            except ValueError:
                print("Error: Please enter a valid amount")
        
        elif choice == '2':
            tracker.view_all_expenses()
        
        elif choice == '3':
            start_date = input("Enter start date (YYYY-MM-DD) [optional]: ").strip() or None
            end_date = input("Enter end date (YYYY-MM-DD) [optional]: ").strip() or None
            tracker.view_expenses_by_date(start_date, end_date)
        
        elif choice == '4':
            tracker.view_expenses_by_category()
        
        elif choice == '5':
            date = input("Enter date (YYYY-MM-DD) [default: today]: ").strip() or str(datetime.today().date())
            tracker.get_daily_summary(date)
        
        elif choice == '6':
            try:
                year = int(input("Enter year (YYYY): ").strip())
                month = int(input("Enter month (1-12): ").strip())
                tracker.get_monthly_summary(year, month)
            except ValueError:
                print("Error: Please enter valid year and month")
        
        elif choice == '7':
            tracker.get_statistics()
        
        elif choice == '8':
            try:
                tracker.view_all_expenses()
                index = int(input("Enter expense index to edit: ").strip())
                category = input("Enter new category [skip to keep current]: ").strip() or None
                description = input("Enter new description [skip to keep current]: ").strip() or None
                amount_str = input("Enter new amount [skip to keep current]: ").strip()
                amount = float(amount_str) if amount_str else None
                tracker.edit_expense(index, category, description, amount)
            except ValueError:
                print("Error: Please enter valid information")
        
        elif choice == '9':
            try:
                tracker.view_all_expenses()
                index = int(input("Enter expense index to delete: ").strip())
                tracker.delete_expense(index)
            except ValueError:
                print("Error: Please enter a valid index")
        
        elif choice == '10':
            print("Thank you for using Expense Tracker. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
