# Lab 05 – Cosine Similarity between Movie Descriptions

## Dataset

**TMDB 5000 Movie Dataset** – Kaggle  
Link: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata  
Fișier folosit: `tmdb_5000_movies.csv` (~5 000 de filme cu titlu, descriere, gen, popularitate etc.)

Câmpul de text folosit: **`overview`** – rezumatul/descrierea fiecărui film.

## Abordare tehnică

### Preprocesare text
Fiecare descriere trece printr-un pipeline de curățare:
- conversie la **litere mici**
- eliminarea **punctuației și cifrelor** (regex)
- eliminarea **stopwords** engleze (NLTK)
- **lemmatizare** (WordNetLemmatizer) – ex. „running" → „run"

### Vectorizare
Se folosește **TF-IDF** (`TfidfVectorizer`, max 10 000 de termeni):  
fiecare descriere devine un vector numeric în spațiul termenilor din corpus.

### Similaritate
**Cosine Similarity** din `sklearn.metrics.pairwise` – calculează cât de „apropiați"  
sunt doi vectori ca direcție, indiferent de lungimea textului:

```
sim(A, B) = (A · B) / (||A|| × ||B||)
```

## Exemple de similaritate

### Pereche 1 – Adaptări ale aceleiași povești: Oliver Twist
| | |
|---|---|
| **Movie A** | Oliver Twist (2005) |
| **Movie B** | Oliver! (1968) |
| **Similaritate** | **0.6351** |

**De ce are sens:** Ambele filme sunt adaptări ale romanului lui Charles Dickens. Descrierile conțin aceiași termeni esențiali: *Oliver*, *orphan*, *London*, *gang*, *street*, *pickpocket*, rezultând cel mai mare scor din dataset.

### Pereche 2 – Documentar și dramatizare a aceluiași eveniment real
| | |
|---|---|
| **Movie A** | The Walk (2015) |
| **Movie B** | Man on Wire (2008) |
| **Similaritate** | **0.6341** |

**De ce are sens:** The Walk este dramatizarea evenimentului descris în documentarul Man on Wire — traversarea pe sârmă a lui Philippe Petit între Turnurile Gemene în 1974. Descrierile ambelor filme conțin aceiași termeni: *Philippe*, *wire*, *Twin Towers*, *tightrope*.

### Pereche 3 – Franciză Pixar
| | |
|---|---|
| **Movie A** | Toy Story 3 (2010) |
| **Movie B** | Toy Story (1995) |
| **Similaritate** | **0.5175** |

**De ce are sens:** Ambele filme descriu aceleași personaje (Woody, Buzz, Andy) și aceeași temă centrală. Vocabularul din overview-uri se suprapune: *Woody*, *Buzz*, *toys*, *Andy*, *life*.

## Fișiere generate
- `top_similar_pairs.csv` – Top 20 perechi de filme cele mai similare (scor + titluri)
- `similarity_matrix_top500.csv` – Subset din matricea de similaritate (top 500 filme după popularitate); matricea completă 4799×4799 este calculată în memorie de script, dar nu este salvată complet (~180 MB)
