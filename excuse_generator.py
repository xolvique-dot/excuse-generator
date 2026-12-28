"""Random excuse generator: a tiny project for practicing Git and GitHub."""
import random

WHO = ["My cat", "My Wi-Fi", "A software update", "My neighbor's parrot", "My toaster"]
DID = ["deleted", "ate", "encrypted", "unplugged"]
WHAT = ["my homework", "the project files", "my alarm clock", "the router"]


def make_excuse():
    return f"{random.choice(WHO)} {random.choice(DID)} {random.choice(WHAT)}."


if __name__ == "__main__":
    count = int(input("How many excuses? "))
    for _ in range(count):
        print(make_excuse())

# Ideas for your first contributions:
#   1. Add more words to the lists
#   2. Ask the user how many excuses they want
#   3. Add a README.md explaining how to run it
