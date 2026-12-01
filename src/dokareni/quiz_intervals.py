import random
import signal
import sys

from dokareni.base import N_NOTES, Note, notes, play_note, pnote

# get notes and direction
RAND_INLUDED_NOTES = notes()  # all
# RAND_INLUDED_NOTES = notes("dmp")  # o triplet
# RAND_INLUDED_NOTES = notes("kfl")  # a triplet
# RAND_INLUDED_NOTES = notes("rzv")  # e triplet
# RAND_INLUDED_NOTES = notes("nst")  # i triplet
# RAND_INLUDED_NOTES = notes("drmzpv")  # cycle of 2s (oe sixet)
# RAND_INLUDED_NOTES = notes("knfslt")  # cycle of 2s (ai sixet)


def colored(letters: str) -> str:
    """Colour a string of note letters, keeping spaces/newlines: colored("dmp mpd")."""
    return "".join(c if c.isspace() else pnote(Note[c]) for c in letters)


def get_random():
    num1 = random.randrange(len(RAND_INLUDED_NOTES))
    # num1 = 10
    num2 = num1
    while num2 == num1:
        num2 = random.randrange(len(RAND_INLUDED_NOTES))
    drct = "/" if random.randrange(2) == 1 else "\\"  # ascending or descending
    # drct = '\\'
    note1 = RAND_INLUDED_NOTES[num1]
    note2 = RAND_INLUDED_NOTES[num2]
    return note1, note2, drct


def notes_dist(note1, note2, drct="/"):
    if drct == "/":
        if note1.num < note2.num:
            return note2.num - note1.num
        else:  # note1.num > note2.num
            return N_NOTES + note2.num - note1.num
    else:  # drct == '\':
        if note1.num > note2.num:
            return note2.num - note1.num
        else:  # note1.num < note2.num
            return note2.num - note1.num - N_NOTES


def play_two_notes(note1, note2, drct="/"):
    # B3 -> Bb3 -> C4 -> Db4
    if drct == "/" and note1.num > note2.num:
        play_note(note1, 3)
        play_note(note2, 4)
    elif drct == "\\" and note1.num < note2.num:
        play_note(note1, 4)
        play_note(note2, 3)
    else:
        lvl = 3 if random.randrange(2) == 1 else 4  # 50% chance
        play_note(note1, lvl)
        play_note(note2, lvl)


# Ctrl+C handler
def signal_handler(sig, frame):
    print("\nYou pressed Ctrl+C!\nThe wheel of notes:")
    print(colored("   td  \n  v  k \n l    r\n p    n\n  s  m \n   zf  "))
    sys.exit(0)


def main():
    print("---- Color Names ----")
    for note in Note:
        print(f"{pnote(note)} {note.full_name} ({note.color_name})")

    print("---- Clockwise Triplets ----")
    print(f"o triplet: {colored('dmp mpd pdm')}")
    print(f"a triplet: {colored('kfl flk lkf')}")
    print(f"e triplet: {colored('rzv zvr vrz')}")
    print(f"i triplet: {colored('nst stn tns')}")
    print("---- Anti-clockwise Triplets ----")
    print(f"o triplet: {colored('dpm pmd mdp')}")
    print(f"a triplet: {colored('klf lfk fkl')}")
    print(f"e triplet: {colored('rvz vzr zrv')}")
    print(f"i triplet: {colored('nts tsn snt')}")
    print("---- Notes in Line ----")
    print(colored(3 * "dkrnmfzsplvt"))

    print("---- Identify the interval (given two notes) ----")
    signal.signal(signal.SIGINT, signal_handler)

    while True:
        note1, note2, drct = get_random()
        # print(f" {pnote(note1)} {drct} {pnote(note2)} : {notes_dist(note1, note2, drct)}")
        dist = notes_dist(note1, note2, drct)
        try:
            print(f" {pnote(note1)} {drct} {pnote(note2)} : ", end="", flush=True)
            play_two_notes(note1, note2, drct)  # uncomment to play note
            ans = int(input())
        except EOFError:  # Ctrl+D
            print("\nBye!")
            return
        except ValueError:
            print("Incorrect input :|")
            print(f"    Actually, {pnote(note1)} {drct} {pnote(note2)} : {dist}")
            continue
        if ans == dist:
            print("    Correct :)")
        else:
            print(f"    Actually, {pnote(note1)} {drct} {pnote(note2)} : {dist}")

    ## TODO: make a second test to give interval and provide the note!
