import time

STOPPED_RATE = 0.02
MOVING_RATE = 0.05


def print_status(total_cost, moving_time, stopped_time, state):
    print("\n--- CURRENT STATUS ---")
    print(f"Cost: {total_cost:.2f} €")
    print(f"Moving time: {moving_time} s")
    print(f"Stopped time: {stopped_time} s")
    print(f"State: {state.upper()}")
    print("----------------------")


def taxi_meter():
    total_cost = 0
    moving_time = 0
    stopped_time = 0

    current_state = "moving"
    last_time = time.time()

    print("\nTrip started.")

    while True:

        print_status(total_cost, moving_time, stopped_time, current_state)

        if current_state == "moving":
            print("\n1. Stop")
            print("2. Finish trip")
            option = input("\nChoose option: ")

        else:
            print("\n1. Move")
            print("2. Finish trip")
            option = input("\nChoose option: ")

        now = time.time()
        elapsed = int(now - last_time)
        last_time = now

        if elapsed > 0:

            if current_state == "moving":
                moving_time += elapsed
                total_cost += elapsed * MOVING_RATE

            else:
                stopped_time += elapsed
                total_cost += elapsed * STOPPED_RATE

        if current_state == "moving":

            if option == "1":
                current_state = "stopped"

            elif option == "2":
                print(f"\nTrip finished. Total price: {total_cost:.2f} €")
                break

            else:
                print("Invalid option.")

        else:

            if option == "1":
                current_state = "moving"

            elif option == "2":
                print(f"\nTrip finished. Total price: {total_cost:.2f} €")
                break

            else:
                print("Invalid option.")


def main():

    print("===================================")
    print("        WELCOME TO F5 TAXIMETER")
    print("===================================")

    print("\nPROGRAM INSTRUCTIONS:")
    print("- Select 'Start trip' to begin a journey.")
    print("- The taxi charges:")
    print("   * 0.05 € per second while moving")
    print("   * 0.02 € per second while stopped")
    print("- During the trip you can:")
    print("   * Stop the taxi")
    print("   * Move again")
    print("   * Finish the trip")
    print("- When the trip ends, the total price is displayed.")
    print("- You can start new trips without closing the program.")
    print("-----------------------------------")

    while True:

        print("\n1. Start trip")
        print("2. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            taxi_meter()

        elif choice == "2":
            print("\nGoodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()