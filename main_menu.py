# main_menu.py

import sys

def safe_import(module_name: str):
    try:
        return __import__(module_name)
    except Exception as e:
        print(f"\n❌ Could not load '{module_name}.py'")
        print("Reason:", e)
        print("Tip: Make sure the file exists in the SAME folder as main_menu.py.\n")
        return None

def run_bmi():
    mod = safe_import("bmi_cli")
    if mod and hasattr(mod, "main"):
        mod.main()
    else:
        print("❌ bmi_cli.py exists but 'main()' function was not found.\n")

def run_sleep():
    mod = safe_import("sleep_insight_cli")
    if mod and hasattr(mod, "main"):
        mod.main()
    else:
        print("❌ sleep_insight_cli.py exists but 'main()' function was not found.\n")

def run_water():
    mod = safe_import("water_intake_cli")
    if mod and hasattr(mod, "main"):
        mod.main()
    else:
        print("❌ water_intake_cli.py exists but 'main()' function was not found.\n")

def menu():
    while True:
        print("\nHEALTH MICRO-INSIGHTS")
        print("---------------------")
        print("1 - BMI insight")
        print("2 - Sleep duration insight")
        print("3 - Daily water intake")
        print("0 - Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            run_bmi()
        elif choice == "2":
            run_sleep()
        elif choice == "3":
            run_water()
        elif choice == "0":
            print("\n👋 Bye!")
            sys.exit(0)
        else:
            print("❌ Invalid option. Please choose 1, 2, 3, or 0.")

if __name__ == "__main__":
    menu()
