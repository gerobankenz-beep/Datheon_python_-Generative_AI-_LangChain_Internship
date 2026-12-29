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

        # validation against empty entry
        if not invoice_text.strip():
            print("Invoice field cannot be empty!\n")
            continue

        try:
            invoice = extract_invoice(invoice_text)

            print(f"Invoice No: {invoice.invoice_number}")
            print(f"Invoice Date: {invoice.invoice_date}")
            print(f"Customer Name: {invoice.customer_name}")
            print(f"Currency: {invoice.currency}")
            print(f"Items: {invoice.items}")
            print(f"Total: {invoice.total_amount}")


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

        if not resume_text.strip():
            print("Resume field cannot be empty!\n")
            continue



        try:
            resume = extract_resume(resume_text)

            print(f"Full name: {resume.full_name}")
            print(f"Email: {resume.email}")
            print(f"Contact: {resume.phone}")
            print(f"Location: {resume.location}")
            print(f"Professional Summary: {resume.professional_summary}")

            #prints education details as a list
            for education in resume.education:
                print(f"Instition name: {education.institution}")
                print(f"Qualification attained: {education.qualification}\n")

            for experience in resume.experience:
                print(f"Experience:\n - {experience}")

            for certification in resume.certifications:
                print(f"Certifications:\n - {certification}")
            
            for skill in resume.skills:
                print(f"My Skills \n- {skill}")

        except ValidationError as e:
            print("Resume Validation failed!")
            print("Please check the Resume information")
            print(e)
        except JSONDecodeError as e:
            print(e)
        except Exception as e:
            print(e)

    elif choice == "3":
        print("Thank you for using AI Document Extractor!")
        break

    else:
        print("\n❗❗Invalid choice, try again\n")
        