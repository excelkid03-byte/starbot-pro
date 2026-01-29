import pandas as pd

def main():
    print("🤖 SIMPLE STATBOT - INTERACTIVE VERSION")
    
    # Ask for file name
    file_name = input("\nEnter CSV file name (or press Enter for sample): ")
    
    if not file_name:
        # Create sample data
        data = {'Month': ['Jan', 'Feb', 'Mar'],
                'Sales': [100, 150, 200]}
        df = pd.DataFrame(data)
        df.to_csv('sample.csv', index=False)
        file_name = 'sample.csv'
        print("Using sample data...")
    
    try:
        # Read the file
        data = pd.read_csv(file_name)
        
        print(f"\n✅ Successfully loaded: {file_name}")
        print(f"   Rows: {len(data)}, Columns: {len(data.columns)}")
        
        while True:
            print("\n" + "-" * 40)
            print("What would you like to know?")
            print("1. Show all data")
            print("2. Show statistics")
            print("3. Calculate total of a column")
            print("4. Show first 5 rows")
            print("5. Exit")
            
            choice = input("\nEnter choice (1-5): ")
            
            if choice == '1':
                print("\n📋 All Data:")
                print(data)
                
            elif choice == '2':
                print("\n📊 Statistics:")
                print(data.describe())
                
            elif choice == '3':
                print(f"\nAvailable columns: {list(data.columns)}")
                column = input("Enter column name to sum: ")
                if column in data.columns:
                    total = data[column].sum()
                    print(f"💰 Total {column}: {total}")
                else:
                    print(f"❌ Column '{column}' not found")
                    
            elif choice == '4':
                print("\n👀 First 5 rows:")
                print(data.head())
                
            elif choice == '5':
                print("\n👋 Goodbye!")
                break
                
            else:
                print("❌ Invalid choice")
                
    except FileNotFoundError:
        print(f"❌ File '{file_name}' not found!")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()