import random

PALETTES = [
    ("#0f2027", "#203a43", "#2c5364"),
    ("#ff7e5f", "#feb47b", "#ff9966"),
    ("#141e30", "#243b55", "#4b6cb7"),
    ("#000000", "#434343", "#1c1c1c")
]

def get_palette():
    return random.choice(PALETTES)
