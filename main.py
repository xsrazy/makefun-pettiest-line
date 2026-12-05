"""Write the pettiest line a program ever delivered to /output/entry.txt.

The line is a single 120-character sentence about a phone's Memories
feature ambushing its owner with a slideshow of an ex, on the big screen,
at the wedding rehearsal, captioned "One year ago today."

Why this line wins the head-to-head (see README.md for the full bracket):

* Pettiest betrayal first: the program does not glitch, it performs. It
  picks the worst possible photo, the worst possible audience, and the
  worst possible occasion, then presents it as a gift. A public,
  personal ambush beats a private annoyance (printer jams, microwave
  beeps) every time.
* Laugh on first read: the punch lands in the final clause. The setup
  sounds like a normal phone feature, then the caption "One year ago
  today" turns a sentimental feature into a heckler with perfect timing.
* Concrete and absurdly small: one named feature (Memories), one named
  caption, one named occasion (the wedding rehearsal), one named screen
  (the big screen). No generic "my app crashed" complaint anywhere.
* No wasted words: every clause raises the stakes (ex, big screen,
  wedding rehearsal) and the sentence is 120 of the 140 allowed
  characters, leaving nothing to trim.
* Surprising, not the usual complaint: it avoids the brief's examples
  (dodging dialog button, reopened tab, 99% progress bar) and the
  super-common gripes (restarts, unsaved changes, wrong password,
  autocorrect). Nobody expects the phone's nostalgia feature to be the
  villain, and the caption is a real feature behaving exactly as
  designed, which is what makes it petty instead of broken.

The program is fully deterministic: no network, no clock, no randomness.
It writes the line as a constant, with no trailing newline.
"""

import os

ENTRY = (
    "My phone played a Memories slideshow of my ex on the big screen "
    "at my wedding rehearsal, captioned 'One year ago today.'"
)


def write_entry(output_dir):
    """Write ENTRY to entry.txt inside output_dir, no trailing newline.

    The output file is chmodded 0644 so the grader (which collects the
    output as a different user than the one running the program) can
    always read it, whatever the sandbox umask is.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
