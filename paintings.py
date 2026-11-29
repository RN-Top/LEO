"""Leonardo's paintings and their
Wikimedia Commons file names.

If a file name is wrong, the app
falls back to a Commons search.
"""

P = {}


def add(name, year, file, search):
    P[name] = {
        "year": year,
        "file": file,
        "search": search,
    }


add("The Last Supper", "1495-1498",
    "The Last Supper - Leonardo Da Vinci"
    " - High Resolution 32x16.jpg",
    "Leonardo Last Supper high resolution")

add("Mona Lisa", "c. 1503-1519",
    "Mona Lisa, by Leonardo da Vinci,"
    " from C2RMF retouched.jpg",
    "Mona Lisa Leonardo C2RMF")

add("Lady with an Ermine", "c. 1489-1491",
    "Lady with an Ermine - Leonardo da"
    " Vinci - Google Art Project.jpg",
    "Lady with an Ermine Leonardo")

add("Annunciation", "c. 1472-1476",
    "Leonardo da Vinci - Annunciazione"
    " - Google Art Project.jpg",
    "Leonardo Annunciazione Uffizi")

add("Virgin of the Rocks (Louvre)",
    "c. 1483-1486",
    "Leonardo Da Vinci - Vergine delle"
    " Rocce (Louvre).jpg",
    "Leonardo Vergine delle Rocce Louvre")

add("Virgin of the Rocks (London)",
    "c. 1495-1508",
    "Leonardo da Vinci Virgin of the"
    " Rocks (National Gallery London).png",
    "Leonardo Virgin of the Rocks"
    " National Gallery London")

add("Ginevra de' Benci", "c. 1474-1478",
    "Leonardo da Vinci - Ginevra de'"
    " Benci - Google Art Project.jpg",
    "Ginevra de Benci Leonardo")

add("Vitruvian Man (drawing)", "c. 1490",
    "Da Vinci Vitruve Luc Viatour.jpg",
    "Vitruvian Man Leonardo")

add("Salvator Mundi", "c. 1500",
    "Leonardo da Vinci, Salvator Mundi,"
    " c.1500, oil on walnut,"
    " 45.4 × 65.6 cm.jpg",
    "Salvator Mundi Leonardo")

add("Baptism of Christ", "c. 1472-1475",
    "Andrea del Verrocchio, Leonardo da"
    " Vinci - Baptism of Christ"
    " - Uffizi.jpg",
    "Verrocchio Leonardo Baptism of Christ")

add("Adoration of the Magi", "1481",
    "Leonardo da Vinci - Adorazione dei"
    " Magi - Google Art Project.jpg",
    "Leonardo Adorazione dei Magi")

add("St John the Baptist", "c. 1513-1516",
    "Leonardo da Vinci - Saint John the"
    " Baptist C2RMF retouched.jpg",
    "Leonardo Saint John the Baptist")

add("Virgin and Child with St Anne",
    "c. 1503-1519",
    "Leonardo da Vinci - Virgin and Child"
    " with St Anne C2RMF retouched.jpg",
    "Leonardo Virgin Child St Anne Louvre")

add("La Belle Ferronniere", "c. 1490-1497",
    "Leonardo da Vinci - La Belle"
    " Ferroniere.jpg",
    "Leonardo La Belle Ferronniere")

add("Benois Madonna", "c. 1478-1480",
    "Leonardo da Vinci - Madonna"
    " Benois.jpg",
    "Leonardo Benois Madonna")

add("Madonna Litta", "c. 1490",
    "Leonardo da Vinci Madonna Litta.jpg",
    "Madonna Litta Leonardo")

add("Madonna of the Carnation",
    "c. 1478-1480",
    "Leonardo da Vinci Madonna of the"
    " Carnation.jpg",
    "Leonardo Madonna of the Carnation")

add("Portrait of a Musician", "c. 1483-1487",
    "Leonardo da Vinci - Portrait of a"
    " Musician.jpg",
    "Leonardo Portrait of a Musician")

add("Saint Jerome in the Wilderness",
    "c. 1480",
    "Leonardo da Vinci - Saint Jerome.jpg",
    "Leonardo Saint Jerome wilderness")

add("La Scapigliata", "c. 1506-1508",
    "Leonardo da Vinci - Head of a"
    " Woman (La Scapigliata).jpg",
    "Leonardo La Scapigliata")

add("Madonna of the Yarnwinder",
    "c. 1501",
    "Leonardo da Vinci - Madonna of the"
    " Yarnwinder.jpg",
    "Leonardo Madonna of the Yarnwinder")

add("Head of Christ (study)", "c. 1494",
    "Leonardo da Vinci - Head of Christ.jpg",
    "Leonardo study head of Christ"
    " Last Supper Brera")

NAMES = list(P.keys())
