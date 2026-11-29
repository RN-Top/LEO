# LEO
# Leonardo Lenses

Look at Leonardo da Vinci's paintings
through different lenses: fold them,
mirror them, flip them, grid them,
replicate them, and lay them on top
of each other.

## Lenses

- **Fold** - fold a painting like
  paper, side to side or top to
  bottom. Slide the fold line anywhere.
  - *Blend both sides* - see both
    halves on top of each other
  - *One side + its mirror* - keep one
    half and reflect it
  - *Difference* - dark areas show
    where the two sides match
  - *Fold again* - fold a second time
    the other way
- **Mirror & Flip** - mirror, flip
  upside down, or rotate, and view it
  next to the original
- **Grid** - rows and columns, a center
  cross, golden ratio lines, diagonals
  and a center circle
- **Replicate** - copy it 2x2 as a
  kaleidoscope, a mirrored pair, or a
  plain repeat
- **Overlay** - stack two paintings
  with blend, difference, multiply or
  screen; flip the second one first
- **Effects** - edges, negative, black
  and white, high contrast, posterize,
  and single color channels

Every view has a save button.

## Paintings

22 works are in the library, loaded
from Wikimedia Commons when the app
runs. You can also upload your own
image.

The Last Supper, Mona Lisa, Lady with
an Ermine, Annunciation, Virgin of the
Rocks (Louvre and London), Ginevra de'
Benci, Vitruvian Man, Salvator Mundi,
Baptism of Christ, Adoration of the
Magi, St John the Baptist, Virgin and
Child with St Anne, La Belle
Ferronniere, Benois Madonna, Madonna
Litta, Madonna of the Carnation,
Portrait of a Musician, Saint Jerome
in the Wilderness, La Scapigliata,
Madonna of the Yarnwinder, and a study
for the Head of Christ.

Some works have attribution debates
(Salvator Mundi, Madonna Litta,
Madonna of the Yarnwinder).

## Files

| File | What it does |
| --- | --- |
| `app.py` | Main app and tabs |
| `paintings.py` | Painting list |
| `fetch.py` | Loads images |
| `fold.py` | Fold lens |
| `lenses.py` | Flip, replicate, overlay, effects |
| `grid.py` | Grid and guide lines |
| `tabs_a.py` | Fold and Flip tabs |
| `tabs_b.py` | Grid, Replicate, Overlay, Effects tabs |
| `saving.py` | Save button |

## Run it

On Streamlit Community Cloud, point
it at this repo with `app.py` as the
main file.

On a computer:

```
pip install -r requirements.txt
streamlit run app.py
```

## Credits

Painting images come from Wikimedia
Commons. The paintings themselves are
in the public domain.

Made by Erin Rae Toppe.
