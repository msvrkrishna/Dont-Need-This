#!/usr/bin/env python3
"""
Credit Card Auto-Detection Script
Automatically detects if a given number is a credit card number.
"""

from credit_card_generator import CreditCardGenerator
import sys


def detect_credit_card_interactive():
    """Interactive mode for credit card detection."""
    generator = CreditCardGenerator()
    
    print("🔍 Credit Card Auto-Detection Tool")
    print("=" * 40)
    print("Enter numbers to check if they are credit card numbers.")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        try:
            number = input("Enter number to check: ").strip()
            
            if number.lower() in ['quit', 'exit', 'q']:
                print("Goodbye! 👋")
                break
            
            if not number:
                print("Please enter a number.")
                continue
            
            # Detect the credit card
            detection = generator.detect_credit_card(number)
            
            print(f"\n🔍 Detection Results:")
            print(f"   Input: {number}")
            print(f"   Is Credit Card: {'✅ YES' if detection['is_credit_card'] else '❌ NO'}")
            
            if detection['is_credit_card']:
                print(f"   Card Type: {detection['card_type'].upper()}")
                print(f"   Formatted: {detection['formatted']}")
                print(f"   Length: {detection['length']} digits")
                print(f"   Luhn Valid: {'✅ Yes' if detection['luhn_valid'] else '❌ No'}")
                print(f"   Confidence: {detection['confidence']:.1%}")
            else:
                print(f"   Reasons: {', '.join(detection['reasons'])}")
            
            print("-" * 40)
            
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"Error: {e}")


def detect_credit_card_batch(numbers):
    """Batch mode for credit card detection."""
    generator = CreditCardGenerator()
    
    print("🔍 Batch Credit Card Detection")
    print("=" * 40)
    
    for i, number in enumerate(numbers, 1):
        detection = generator.detect_credit_card(number)
        status = "✅ CREDIT CARD" if detection['is_credit_card'] else "❌ NOT A CREDIT CARD"
        
        print(f"{i:2}. {number}")
        print(f"    Result: {status}")
        
        if detection['is_credit_card']:
            print(f"    Type: {detection['card_type'].upper()}")
            print(f"    Formatted: {detection['formatted']}")
            print(f"    Valid: {'Yes' if detection['luhn_valid'] else 'No'}")
        else:
            print(f"    Reasons: {', '.join(detection['reasons'])}")
        print()


def main():
    """Main function with command line support."""
    if len(sys.argv) > 1:
        # Command line mode - check provided numbers
        numbers = sys.argv[1:]
        detect_credit_card_batch(numbers)
    else:
        # Interactive mode
        detect_credit_card_interactive()


if __name__ == "__main__":
    main()
