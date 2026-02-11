import random

QUOTES = [
    "Stars can't shine without darkness.",
    "Your pain is shaping your power.",
    "Small steps today, big future tomorrow.",
    "Silence speaks when words fail.",
    "You survived 100% of your worst days."
]

def generate_quote():
    return random.choice(QUOTES)
