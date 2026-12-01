import random

from dokareni.base import Note, notes, play_note, pnote

# get notes and direction
RAND_INCLUDED_NOTES = notes()  # all


def get_random():
    note1 = random.choice(RAND_INCLUDED_NOTES)
    drct = random.choice(["/", "\\"])  # ascending or descending
    return note1, drct


# guess intervals: `keep` different ones, sorted
def get_random_intervals(intr=(3, 6, 9), keep=3):
    return sorted(random.sample(intr, keep))


def check(root_note, drct, guess_intr, ans=()):
    is_correct = True
    correct_notes = []
    for i, dist in enumerate(guess_intr):
        if drct == "/":
            correct_note_num = (root_note.num + dist) % 12
        else:  # drct == "\":
            correct_note_num = (root_note.num + 12 - dist) % 12
        correct_note = Note.from_num(correct_note_num)
        correct_notes.append(correct_note)
        # if len(ans) <= i or ans[i] != correct_note.syl:
        if len(ans) <= i or ans[i] != correct_note.let:
            is_correct = False
    return is_correct, correct_notes


def main():
    print("---- Identify the notes (given the intervals) ----")

    while True:
        root_note, drct = get_random()
        # guess_intr = [1,2,3]
        guess_intr = get_random_intervals([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], keep=2)
        try:
            print(f" {pnote(root_note)} {drct} {guess_intr}: ", end="", flush=True)
            play_note(root_note)
            inp = input()
            ans = inp.strip().split()
        except (EOFError, KeyboardInterrupt):  # Ctrl+D / Ctrl+C
            print("\nBye!")
            return
        except ValueError:
            print("Incorrect input :|")
            is_correct, correct_notes = check(root_note, drct, guess_intr)
            print(f"    Actually, the notes were {' '.join([pnote(x) for x in correct_notes])}")
            continue
        is_correct, correct_notes = check(root_note, drct, guess_intr, ans)
        if is_correct:
            print("    Correct :)")
            # print(f"    Correct :), the notes were {' '.join([pnote(x) for x in correct_notes])}")
        else:
            print(f"    Actually, the notes were {' '.join([pnote(x) for x in correct_notes])}")
