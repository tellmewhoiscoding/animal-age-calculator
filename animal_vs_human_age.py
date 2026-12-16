import time

def draw_celebration():
    """Draws a fun smiley face / paw celebration using turtle graphics (works on desktop Python)."""
    try:
        import turtle
        screen = turtle.Screen()
        screen.bgcolor("lightyellow")
        screen.title("Animal Age Calculator Celebration!")
        t = turtle.Turtle()
        t.speed(6)
        t.pensize(4)

        # Draw yellow face
        t.penup()
        t.goto(0, -80)
        t.pendown()
        t.color("orange", "gold")
        t.begin_fill()
        t.circle(80)
        t.end_fill()

        # Left eye
        t.penup()
        t.goto(-30, 15)
        t.pendown()
        t.color("black")
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        # Right eye
        t.penup()
        t.goto(30, 15)
        t.pendown()
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        # Big smile
        t.penup()
        t.goto(-40, -15)
        t.setheading(-60)
        t.pendown()
        t.circle(45, 120)

        t.hideturtle()
        time.sleep(2)
        screen.bye()
    except Exception:
        # Safely skips if running in a text-only environment like Google Colab
        pass


print("         🐾WELCOME TO THE ULTIMATE ANIMAL AGE CALCULATOR! 🐾")
print("         Find out how old you would be as 13 amazing creatures!")
print("         -------------------------------------------------------")

name = await input("What is your name? ")

while True:
    # Step 1: Safely get the kid's age
    try:
        age = float(await input(f"\nHi {name}! How old are you? (Type a number like 7): "))
        if age < 0:
            print("Oops! Age can't be less than 0. Try again!")
            continue
    except ValueError:
        print("Oops! Please type a number like 6, 7, or 8.")
        continue

    # Step 2: Show the categorized animal menu
    print("\n--- PICK AN ANIMAL ---")
    print("🐾 Pets & Common Animals:")
    print("  1. Dog (Medium Breed) 🐶")
    print("  2. Hamster 🐹")
    print("  3. Pigeon 🕊️")
    print("\n🦅 Birds & Reptiles:")
    print("  4. Bald Eagle 🦅")
    print("  5. Cockatoo & Macaw (Large Parrot) 🦜")
    print("  6. Giant Tortoise 🐢")
    print("\n🦖 Giants & Prehistoric Creatures:")
    print("  7. African Elephant 🐘")
    print("  8. T-Rex Dinosaur 🦖")
    print("\n⏳ Extreme Lifespans:")
    print("  9. Mayfly 🪰")
    print(" 10. Housefly 🦟")
    print(" 11. Bowhead Whale 🐋")
    print(" 12. Greenland Shark 🦈")
    print(" 13. Immortal Jellyfish 🪼")
    print("-------------------------------------------------------")

    choice = (await input("Type a number from 1 to 13: ")).strip()

    # Step 3: Dramatic thinking pause!
    print("\nCalculating your animal age... 🧮")
    time.sleep(1.2)
    print("Checking animal science facts... 🔬")
    time.sleep(1.2)
    print("\n=======================================================")

    # Step 4: Calculate and show the result + scientific reasoning
    if choice == "1":
        if age <= 15:
            animal_age = round(age / 15, 2)
        elif age <= 24:
            animal_age = round(1 + (age - 15) / 9, 2)
        else:
            animal_age = round((age - 24) / 5 + 2, 2)
        print(f"🐶 WOOF! {name}, you are {animal_age} years old in Dog Years!")
        print("💡 WHY? Dogs grow up super fast! Their first year equals ~15 human years,")
        print("   their second year reaches ~24, and after that they age ~5 human years per dog year.")

    elif choice == "2":
        animal_age = round(age / 32, 2)
        print(f"🐹 SQUEAK! {name}, you are {animal_age} years old in Hamster Years!")
        print("💡 WHY? Hamsters live about 2.5 years and become adults in just 6–8 weeks.")
        print("   One human year is like 32 hamster years (or ~11–12 hamster days)!")

    elif choice == "3":
        wild_age = round(age / 13.3, 2)
        pet_age = round(age / 5.3, 2)
        print(f"🕊️ COO! {name}, you are {wild_age} years old as a Wild Pigeon (or {pet_age} as a Pet Pigeon)!")
        print("💡 WHY? Wild pigeons average 6 years because of predators, while protected")
        print("   pet or city pigeons often reach 15 years!")

    elif choice == "4":
        if age <= 20:
            animal_age = round(age / 5, 2)
        else:
            animal_age = round((age - 20) / 2.5 + 4, 2)
        print(f"🦅 SCREECH! {name}, you are {animal_age} years old in Bald Eagle Years!")
        print("💡 WHY? Bald eagles take 4–5 years to get their white head feathers (~20 human years),")
        print("   and they live about 25–30 years in the wild.")

    elif choice == "5":
        animal_age = round(age * 0.85, 2)
        print(f"🦜 SQUAWK! {name}, you are {animal_age} years old in Parrot Years!")
        print("💡 WHY? Cockatoos and macaws grow up slowly and live 60 to 80+ years,")
        print("   making their timeline almost identical to humans!")

    elif choice == "6":
        animal_age = round(age * 1.5, 2)
        print(f"🐢 SPLASH! {name}, you are {animal_age} years old in Giant Tortoise Years!")
        print("💡 WHY? Giant tortoises take 20–25 years to grow up and commonly live")
        print("   120 to 150+ years (some over 180)!")

    elif choice == "7":
        animal_age = round(age * 0.85, 2)
        print(f"🐘 TRUMPET! {name}, you are {animal_age} years old in African Elephant Years!")
        print("💡 WHY? African elephants become teenagers around age 12–15, adults in")
        print("   their 20s, and live 65–70 years—almost just like humans!")

    elif choice == "8":
        if age <= 20:
            animal_age = round(age * 0.9, 2)
        else:
            animal_age = round((age - 20) / 6 + 18, 2)
        print(f"🦖 ROAR! {name}, you are {animal_age} years old in T-Rex Dinosaur Years!")
        print("💡 WHY? Bone growth rings show T-Rex had a giant teenage growth spurt,")
        print("   reaching full size around age 18–20 and rarely living past 30!")

    elif choice == "9":
        days = round(age * 0.0125, 3)
        hours = round(age * 0.3, 2)
        print(f"🪰 BUZZ! {name}, you are {hours} HOURS old ({days} days) as an Adult Mayfly!")
        print("💡 WHY? After living underwater as a nymph, a winged adult mayfly only")
        print("   lives for 24 hours (1 single day)!")

    elif choice == "10":
        animal_age = round(age * 0.35, 2)
        print(f"🦟 ZZZ! {name}, you are {animal_age} DAYS old in Housefly Time!")
        print("💡 WHY? A housefly lives about 28 days (4 weeks). Every ~2.8 human")
        print("   years equals just 1 day of a housefly's life!")

    elif choice == "11":
        animal_age = round(age * 2.5, 2)
        print(f"🐋 WHOOSH! {name}, you are {animal_age} years old in Bowhead Whale Years!")
        print("💡 WHY? Bowhead whales are the longest-living mammals on Earth,")
        print("   regularly living over 200 years!")

    elif choice == "12":
        animal_age = round(age * 4.5, 2)
        print(f"🦈 CHOMP! {name}, you are {animal_age} years old in Greenland Shark Years!")
        print("💡 WHY? Greenland sharks grow less than 1 cm a year, don't become adults")
        print("   until age 150, and can live 350 to 400+ years!")

    elif choice == "13":
        print(f"🪼 BLOOP! {name}, your Immortal Jellyfish age is... 0 (INFINITE LOOP)!")
        print("💡 WHY? Whenever an Immortal Jellyfish gets hurt or stressed, it turns")
        print("   its cells back into a baby polyp and starts life all over again!")

    # Secret Easter Egg!
    elif choice == "99":
        print(f"👽 SECRET EASTER EGG UNLOCKED! {name}, you are {int(age * 1000)} in Space Alien Years!")
        print("💡 WHY? On Planet Zorgon, 1 Earth year equals 1,000 Alien orbits!")

    else:
        print("BEEP BOOP! Please pick a number between 1 and 13 next time!")

    print("=======================================================")

    # Step 5: Draw celebration turtle graphic (on desktop Python)
    time.sleep(5)
    draw_celebration()

    # Step 6: Ask if they want to play again
    again = (await input("\nDo you want to try another animal? (yes or no): ")).strip().lower()
    if again not in ["yes", "y"]:
        print(f"\nBye {name}! Thanks for playing the Animal Age Calculator! 👋🐾")
        break
