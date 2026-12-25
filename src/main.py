
from src.ingestion import load_company_file
from src.validation import validate_transactions
from src.cleaning import clean_transactions

def main():
    print("================================")
    print("       HARVEST IQ PROJECT")
    print("================================")

    print("1. Data ingestion module ready")
    print("2. Data validation module ready")
    print("3. Data cleaning module ready")

    print("\nHarvestIQ pipeline initialized!")

if __name__ == "__main__":
    main()
  
