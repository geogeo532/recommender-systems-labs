# Laborator 6: Sistem de recomandare cu Recombee - interacțiuni și recomandări

## Date de intrare

**Catalog de item-uri:** `../lab02/imdb_top_1000.csv` (1000 filme, încărcate în Recombee la Laboratorul 3)

## Utilizatori și interacțiuni generate

- **21 utilizatori** creați automat (`cascade_create=True`): `user_001` .. `user_020` + `demo_user`
- **153 interacțiuni `AddDetailView`** trimise prin `Batch` (100 + 53), generate aleator (seed=42) peste utilizatori și item-uri existente, plus 3 vizualizări „seed” dedicate lui `demo_user`
- Verificat în Recombee Admin UI → **Users**: 21 utilizatori listați → **Interactions** (tab `demo_user`): evenimente `Detail View` înregistrate cu timestamp

## Exemplu de recomandări (`RecommendItemsToUser`, `demo_user`, count=5)

| # | itemId | Titlu | Gen | Rating IMDB |
|---|---|---|---|---|
| 1 | 583 | Captain America: Civil War | Action, Adventure, Sci-Fi | 7.8 |
| 2 | 482 | Edge of Tomorrow | Action, Adventure, Sci-Fi | 7.9 |
| 3 | 737 | Captain America: The Winter Soldier | Action, Adventure, Sci-Fi | 7.7 |
| 4 | 113 | A Clockwork Orange | Crime, Drama, Sci-Fi | 8.3 |
| 5 | 8 | Inception | Action, Adventure, Sci-Fi | 8.8 |

Recomandările reflectă genurile (Action/Adventure/Sci-Fi) ale item-urilor vizualizate inițial de `demo_user`.
