# Candidates (one gag each, present-tense action, concrete time evidence,
# ending on image/action/dialogue, no "because" explanation):
# 1. Shower rehearsal: "Sorry, your text sat open for 3 days while I
#    rehearsed a casual reply in the shower - I'm sending the shower
#    version now, towel and all."
#    Self-review: towel image lands, but rehearsing-in-head is a crowded
#    cluster this round; weaker present action.
# 2. Fake departure: "Sorry - I typed 'leaving now' at 9:04, stayed for
#    one more scroll, and I'm currently power-walking past your street
#    pretending this was the plan."
#    Self-review: strong confession + live sprint, but it reads more
#    late-arrival than late-reply, and the ending explains itself.
# 3. Phone staring contest (CHOSEN): saw it at 7:12, hid the phone
#    face-down, 11 hours later the phone talks back. Confession with a
#    cost (11 hours), the phone is actively beating the sender right
#    now, and it ends on dialogue instead of a summary. Avoids the
#    crowded brain/replied-in-head/shampoo/five-hours clusters.
import os

LINE = (
    "Sorry, I saw this at 7:12, flipped my phone face-down so it "
    "couldn't see me, and 11 hours later it's buzzing at me again "
    "like, 'your move.'"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
