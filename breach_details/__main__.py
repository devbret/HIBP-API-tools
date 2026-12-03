from .lookup import get_breach_details

if __name__ == "__main__":
    breach_name = input("Enter the name of the breach to get details: ")
    get_breach_details(breach_name)
