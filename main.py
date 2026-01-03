import re, random
import colorama
from colorama import Fore, Style

# initialize colorama (autoreset ensures colors are reset after each print statment)
colorama.init(autoreset=True)

# create some destinations and joke data
destinations = {
    'beaches': ['Bali', 'Maldives', 'Phuket'],
    'mountains': ['Everest', 'Mount Kilimanjaro', 'Mount Fuji'],
    'cities': ['New York', 'London', 'Tokyo'],
}

jokes=[
    "Why don't the programmers like nature? Because it has too many bugs",
    "Why did the computer go to the doctor? Because it had a virus",
    "Why do travellers always feel warm? Because they go to hot spots"
]

# helper function to normalize user input (remove the extra spaces and covert to lowercase)
def normalize_input(user_input):
    return re.sub(r"\s+", "", user_input.strip().lower())

# provide travel recommendations (recursive if the user rejects suggestions)
def recommend():
    print(f"{Fore.CYAN}TravelBot: Beaches, mountains or cities?")
    preference = input(f"{Fore.YELLOW}You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(f"{Fore.GREEN}TravelBot: How about {suggestion}?")
        print(f"{Fore.CYAN}TravelBot: Did you like it? (yes/no)")
        answer = input(f"{Fore.YELLOW}You: ").lower()

        if answer == 'yes':
            print(f"{Fore.GREEN}TravelBot: Awesome! Enjoy {suggestion}")
        elif answer == 'no':
            print(f"{Fore.CYAN}TravelBot: let me try another one!")
            recommend()
        else:
            print(f"{Fore.CYAN}TravelBot: let me try again!")
            recommend()
    
    else:
        print(f"{Fore.RED}TravelBot: Sorry I don't have that type of suggestions")
    
    show_help()

# offer packing trips on user destinations and duration
def packing_tips():
    print(f"{Fore.CYAN}TravelBot: Where to?")
    location = normalize_input(input(f"{Fore.YELLOW}You:"))
    print(f"{Fore.CYAN}TravelBot: How many days?")
    days = normalize_input(input(f"{Fore.YELLOW}You: "))

    print(f"{Fore.CYAN}TravelBot:Packing tips for {days} days in {location}:")
    print(f"{Fore.CYAN}-Pack versatile clothes")
    print(f"{Fore.CYAN}-Bring chargers and adapters")
    print(f"{Fore.CYAN}-Check the weather forecast")

# tell a random joke
def tell_joke():
    print(f"{Fore.CYAN}TravelBot: {random.choice(jokes)}")

# display help menu
def show_help():
    print(f"I can:")
    print(f"{Fore.CYAN}-recommend places to visit(say: 'recommendation')")
    print(f"{Fore.CYAN}-give packing tips(say: 'tips')" )
    print(f"{Fore.CYAN}-tell a joke(say: 'joke')")
    print(f"{Fore.CYAN}-Type 'exit' or 'bye' to quit")

# main chat loop
def chat():
    print(f"{Fore.CYAN}TravelBot: Hello! I am TravelBot.")
    name = input(f"{Fore.YELLOW}TravelBot: Your name?")
    print(f"{Fore.GREEN}TravelBot: Nice to meet you {name}")

    show_help()

    while True:
        user_input = input(f"{Fore.YELLOW}You: ")
        user_input = normalize_input(user_input)

        if "recommendation" in user_input or "suggest" in user_input:
            recommend()
        elif 'tips' in user_input:
            packing_tips()
        elif 'joke' in user_input:
            tell_joke()
        elif 'help' in user_input:
            show_help()
        elif 'exit' in user_input or 'bye' in user_input:
            print(f"{Fore.GREEN}TravelBot: Goodbye {name}!")
            break
        else:
            print(f"{Fore.RED}TravelBot: I don't understand Could you rephrase that?")

# run the main chat loop
if __name__ == "__main__":
    chat()