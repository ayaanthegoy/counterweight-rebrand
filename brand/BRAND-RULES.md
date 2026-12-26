# Counterweight brand

Counterweight maintains and repairs lifts. Our readers are property managers and the people who live in their buildings. Most of them hear from us when something has stopped working.

## The one idea
A lift moves because something of equal weight moves the other way. Every layout has two blocks: one sits high, one sits low. One carries the message, the other carries what backs it up (a date, a number, a picture, a phone number). Never centre everything. Never line both blocks up at the top.

## Colour
Use `tokens.css`. These five and nothing else, no tints.
- Primer #F4B9C4: the main ground. Flat and edge to edge.
- Oxide #4B0F1C: all text on light grounds, and the dark ground.
- Brake #D12E12: one thing per page, the thing to act on. White text only. Never as text on Primer.
- Enamel #FFFDFB: paper, and text on Oxide or Brake.
- Galv #C9CDD0: machinery and quiet surfaces. Never behind long text.

## Type
Archivo, from Google Fonts with its width axis. Nothing else.
- Headlines: weight 750, width 75%, line height 0.95, sentence case, left aligned.
- Big numbers: weight 800, width 62%. Set them very large.
- Text: weight 400, width 100%, line height 1.5, under 65 characters a line.

## Shape
Square corners. Flat colour. No gradients, shadows, outlines around cards, pill buttons, icons in circles, emoji or stock photos. Pictures are flat drawings of real lift parts and buildings.

## Logo
Use `mark.svg`: two equal bars, left one low, right one high. Never level them, flip them or put them in a box. Wordmark: "Counterweight", Archivo 700, width 100%.

## Voice
Say what is happening, when, and what the reader can do. Short sentences. Name the day and the time.
- Yes: "The left-hand lift is off from Tuesday 9am to Thursday 5pm."
- No: "We are pleased to announce essential upgrade works."
Banned: seamless, solutions, elevate, cutting-edge, apologise for any inconvenience, state-of-the-art, peace of mind, world-class, unlock.
Never invent facts, reviews or numbers. Leave a clear blank and tell the person what is missing.

## Before you hand it over
1. Run `python3 check_brand.py <file>` from this folder and fix everything it reports.
2. Look at it once. Is one block high and one low? Is there exactly one Brake item? Could a competitor use this page by swapping the logo? If so, redo it.
