from analyzer import analyze_password_strength
import getpass

def main():
    print("="*40)
    print("Password strength analyzer")
    print("="*40)

    while True:
        print("\n choose an option:")
        print("1. password analysis")
        print("2. Exit")

        choice = input("Your choice (1 or 2):").strip()
        if choice == "1":
            password = getpass.getpass("Enter Your Password:")
            if not password:
                print("Error: Password cant be EMPTY")
                continue
            result = analyze_password_strength(password)

            print("\n" + "-" * 30)
            print(f"your password: {'*' * len(password)}")
            print(f"score: {result['score']}/6")
            print(f"strength: {result['strength']}")

            if result["feedback"]:
                print("feedback:")
                for tip in result["feedback"]:
                    print(f" -{tip}")
            print("-"*30)
        elif choice == "2":
            print("GoodBye")
            break
        else:
            print("Invalid Choice. Choose 1 or 2.")
if __name__=="__main__":
    main()