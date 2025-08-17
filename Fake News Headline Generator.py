import random

subjects = ["President", "Celebrity", "Alien", "Billionaire", "Robot"]
verbs = ["eats", "destroys", "steals", "hacks", "creates"]
objects = ["moon", "stock market", "vaccines", "economy", "internet"]
places = ["in New York", "on Mars", "at the White House", "in a secret lab"]

def generate_fake_headline():
    subject = random.choice(subjects)
    verb = random.choice(verbs)
    obj = random.choice(objects)
    place = random.choice(places)
    return f"{subject} {verb} {obj} {place}!"

print("📰 Fake News Headline:")
print(generate_fake_headline())
