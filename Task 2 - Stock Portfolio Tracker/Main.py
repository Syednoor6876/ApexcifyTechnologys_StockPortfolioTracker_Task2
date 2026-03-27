# Import csv module for writing portfolio data to CSV files
import csv
# Import datetime module for adding timestamps to saved files
from datetime import datetime

# Hardcoded dictionary containing available stock symbols and their current prices (in USD)
STOCK_PRICES = {  # Define dictionary to store stock symbol:price pairs
    "AAPL": 180,   # Apple Inc. stock price
    "TSLA": 250,   # Tesla Inc. stock price
    "GOOGL": 140,  # Alphabet Inc. (Google) stock price
    "MSFT": 380,   # Microsoft Corporation stock price
    "AMZN": 175,   # Amazon.com Inc. stock price
    "META": 485,   # Meta Platforms Inc. stock price
    "NVDA": 875,   # NVIDIA Corporation stock price
    "AMD": 165,    # Advanced Micro Devices Inc. stock price
    "NFLX": 625,   # Netflix Inc. stock price
    "INTC": 45     # Intel Corporation stock price
}  # End of STOCK_PRICES dictionary definition

def display_stock_prices():
    """Display available stocks and their prices"""
    # Print top border line (50 '=' chars) with leading newline for section separation
    print("\n" + "="*50)
    # Print main title of the stocks list section
    print("AVAILABLE STOCKS AND PRICES")
    # Print separator line under title (50 '=' chars)
    print("="*50)
    # Loop through all items in STOCK_PRICES dict (symbol, price pairs)
    for symbol, price in STOCK_PRICES.items():
        # Print each stock formatted: 2 spaces, symbol padded to 6 chars, colon, dollar-formatted price (comma, 2 decimals)
        print(f"  {symbol:6s} : ${price:,.2f}")
    # Print bottom border line (50 '=' chars) with newline to close section
    print("="*50 + "\n")

def get_portfolio():
    """Get stock names and quantities from user"""
    # Initialize empty dict to store user's portfolio (stock:quantity)
    portfolio = {}
    
    # Prompt user to start entering their portfolio details
    print("\nEnter your portfolio (stock symbol and quantity)")
    # Instruct user on how to exit input loop
    print("Type 'done' when finished\n")
    
    # Enter infinite loop to collect stocks until user says 'DONE'
    while True:
        # Get stock symbol input, strip whitespace, convert to uppercase
        stock = input("Enter stock symbol (or 'done' to finish): ").strip().upper()
        
        # Check if user wants to finish entering stocks
        if stock == 'DONE':
            # Exit the input loop
            break
        
        # Validate if entered stock exists in available STOCK_PRICES
        if stock not in STOCK_PRICES:
            # Display error and list available stocks for reference
            print(f"  Error: '{stock}' not found in available stocks!")
            # Call function to show available stocks
            display_stock_prices()
            # Skip to next iteration
            continue
        
        # Try to parse quantity input with error handling
        try:
            # Get quantity input for the specific stock
            quantity = int(input(f"Enter quantity of {stock}: "))
            # Validate quantity is positive
            if quantity <= 0:
                # Show error for invalid quantity
                print("  Error: Quantity must be positive!")
                # Skip to next iteration
                continue
            
            # Check if stock already exists in portfolio
            if stock in portfolio:
                # Add to existing quantity for this stock
                portfolio[stock] += quantity
            else:
                # Add new stock with its quantity
                portfolio[stock] = quantity
                
            # Confirm addition to user
            print(f"  Added {quantity} shares of {stock}\n")
            
        # Catch invalid number input (non-integer)
        except ValueError:
            # Show error message for invalid input
            print("  Error: Please enter a valid number!")
    
    # Return completed portfolio dict when loop ends
    return portfolio

def calculate_investment(portfolio):
    """Calculate total investment value"""
    # Initialize total investment value to 0
    total_value = 0
    # Initialize empty list to store detailed stock info
    details = []
    
    # Loop through each stock and quantity in user's portfolio
    for symbol, quantity in portfolio.items():
        # Get current price for this stock from STOCK_PRICES
        price = STOCK_PRICES[symbol]
        # Calculate individual stock value (price * quantity)
        value = price * quantity
        # Add this stock's value to running total
        total_value += value
        # Create dict with details for this stock
        details.append({
            'symbol': symbol,      # Stock symbol
            'quantity': quantity,  # Number of shares
            'price': price,        # Current price per share
            'value': value         # Total value for this stock
        })
    
    # Return details list and total value as tuple
    return details, total_value

def display_results(details, total_value):
    """Display portfolio details and total investment"""
    # Print top border (60 '=' chars) with newline
    print("\n" + "="*60)
    # Print main title for portfolio summary
    print("PORTFOLIO INVESTMENT SUMMARY")
    # Print separator line (60 '=' chars)
    print("="*60)
    # Print column headers with proper alignment
    print(f"{'Symbol':<10} {'Qty':<8} {'Price':<12} {'Value':<15}")
    # Print horizontal separator line (60 '-')
    print("-"*60)
    
    # Loop through each stock detail
    for item in details:
        # Print formatted row for each stock: symbol, qty, price, value (aligned)
        print(f"{item['symbol']:<10} {item['quantity']:<8} ${item['price']:,.2f}    ${item['value']:,.2f}")
    
    # Print separator before total
    print("-"*60)
    # Print grand total investment value, right-aligned
    print(f"{'TOTAL INVESTMENT:':<30} ${total_value:,.2f}")
    # Print bottom border (60 '=' chars) with newline
    print("="*60 + "\n")

def save_to_csv(details, total_value, filename="portfolio_result.csv"):
    """Save portfolio results to CSV file"""
    # Generate current timestamp in specific format for records
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Open CSV file in write mode with proper newline handling
    with open(filename, 'w', newline='') as file:
        # Create CSV writer object for this file
        writer = csv.writer(file)
        
        # Header - write app title
        writer.writerow(["Stock Portfolio Tracker - Results"])
        # Header - write generation timestamp
        writer.writerow(["Generated:", timestamp])
        # Header - empty row for spacing
        writer.writerow([])
        
        # CSV column headers
        writer.writerow(["Symbol", "Quantity", "Price ($)", "Value ($)"])
        
        # Write data rows for each stock
        for item in details:
            writer.writerow([item['symbol'], item['quantity'], item['price'], item['value']])
        
        # Empty row before total
        writer.writerow([])
        # Total row (symbol=TOTAL, empty qty/price, value in last column)
        writer.writerow(["TOTAL", "", "", total_value])
    
    # Confirm file save to user
    print(f"Results saved to: {filename}\n")
    # Return filename for reference
    return filename

def save_to_txt(details, total_value, filename="portfolio_result.txt"):
    """Save portfolio results to TXT file"""
    # Generate timestamp for TXT file header
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Open TXT file in write mode
    with open(filename, 'w') as file:
        # Write top border (60 '=')
        file.write("="*60 + "\n")
        # Write app title
        file.write("STOCK PORTFOLIO TRACKER - RESULTS\n")
        # Write separator
        file.write("="*60 + "\n")
        # Write timestamp with newline and spacing
        file.write(f"Generated: {timestamp}\n\n")
        
        # Write formatted column headers
        file.write(f"{'Symbol':<10} {'Qty':<8} {'Price':<12} {'Value':<15}\n")
        # Write separator line
        file.write("-"*60 + "\n")
        
        # Write each stock row
        for item in details:
            # Format and write each stock line matching display format
            file.write(f"{item['symbol']:<10} {item['quantity']:<8} ${item['price']:,.2f}    ${item['value']:,.2f}\n")
        
        # Separator before total
        file.write("-"*60 + "\n")
        # Write total investment line
        file.write(f"{'TOTAL INVESTMENT:':<30} ${total_value:,.2f}\n")
        # Bottom border
        file.write("="*60 + "\n")
    
    # Confirm TXT save to user
    print(f"Results saved to: {filename}\n")
    # Return filename
    return filename

def main():
    # Print app top border with newline
    print("\n" + "="*60)
    # Print centered app title
    print("    STOCK PORTFOLIO TRACKER")
    # Print app bottom title border
    print("="*60)
    
    # Display list of available stocks and prices first
    display_stock_prices()
    
    # Collect user's portfolio input
    portfolio = get_portfolio()
    
    # Check if portfolio is empty (no stocks entered)
    if not portfolio:
        # Show message and exit if no input
        print("No stocks entered. Exiting...\n")
        # Return from main to exit program
        return
    
    # Calculate portfolio details and total value
    details, total_value = calculate_investment(portfolio)
    
    # Show formatted portfolio summary to user
    display_results(details, total_value)
    
    # Ask user if they want to save results to file
    save = input("Save results to file? (y/t/c for both): ").strip().lower()
    
    # If user chooses CSV only
    if save in ('y', 'yes'):
        # Save to CSV file
        save_to_csv(details, total_value)
    # If user chooses both formats
    elif save in ('c', 'both'):
        # Save to CSV
        save_to_csv(details, total_value)
        # Save to TXT
        save_to_txt(details, total_value)
    # If user chooses TXT only
    elif save in ('t', 'txt'):
        # Save to TXT file
        save_to_txt(details, total_value)
    
    # Final thank you message
    print("Thank you for using Stock Portfolio Tracker!")

# Standard Python idiom to run main() only if script executed directly (not imported)
if __name__ == "__main__":
    # Call the main function to start the program
    main()
