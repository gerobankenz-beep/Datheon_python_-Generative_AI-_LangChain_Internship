from pydantic import ValidationError
from extractor import extract_resume, extract_invoice
from json import JSONDecodeError

while True:
    print("================================")
    print("   AI DOCUMENT EXTRACTOR")
    print("================================")

    print("1. Extract Invoice")
    print("2. Extract Resume")
    print("3. Exit Application")

    choice = input("Select document type (1 or 2): ").strip()

    if choice == "1": 

        invoice_text = input("\nEnter invoice text: ")

        try:
            invoice = extract_invoice(invoice_text)

            print(f"Invoice No: {invoice.invoice_number}")
            print(f"Invoice Date: {invoice.invoice_date}")
            print(f"Customer Name: {invoice.customer_name}")
            print(f"Currency: {invoice.currency}")

            for item in invoice.items:
                print(f"Item Name: {item.item_name}\n Price: {item.unit_price}\n Qty: {item.quantity}\n")
            print(f"Total Amount: {invoice.total_amount:,.2f}")

            print("Your Invoice was extracted successfully 👏👏")

        except ValidationError as e:
            print("Invoice validation failed.")
            print("Please check the invoice information.")
            print(e)

        except JSONDecodeError as e:
            print("Invalid JSON response:", e)

        except Exception as e:
            print("An unexpected error occurred:", e)

    elif choice == "2":

        resume_text = input("\nEnter resume text: ")

        try:
            resume = extract_resume(resume_text)

            print(f"Full name: {resume.full_name}")
            print(f"Email: {resume.email}")
            
            for item in resume.skills:
                print(f"->{item}")

        except ValidationError as e:
            print(e)
        except JSONDecodeError as e:
            print(e)
        except Exception as e:
            print(e)

    elif choice == "3":
        print("Thanks for time! 🙏🙏")
        break

    else:
        print("\n❗❗Invalid choice, try again\n")
        