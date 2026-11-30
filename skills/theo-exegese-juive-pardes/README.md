# theo-exegese-juive-pardes

Ce répertoire contient le skill `theo-exegese-juive-pardes`, un agent orchestrateur conçu pour l'analyse multicouche des textes bibliques selon la méthode traditionnelle du PaRDeS (Peshat, Remez, Derash, Sod). Ce skill intègre la rigueur de l'exégèse juive classique (Midrash, Kabbale, Mefarshim) tout en permettant des applications prophétiques ou typologiques (ex: connexions avec le Nouveau Testament).

## Comment l'invoquer

Faites appel à l'agent dans votre prompt en mentionnant le PaRDeS, l'exégèse juive, le Midrash, ou en appelant explicitement le skill par son nom, suivi de la référence à analyser. 

**Exemple :**
`@theo-exegese-juive-pardes Analyse la parabole de l'Enfant Prodigue (Luc 15:11-32)`

L'agent exécutera séquentiellement les 4 niveaux :
1. **Peshat** (Sens Littéral) : Identifiera l'aspérité textuelle et le contexte socio-historique sensible (ex: l'infraction de la demande d'héritage, l'humiliation du père qui court).
2. **Remez** (Allusion) : Cherchera les connexions cachées ou sémantiques (ex: le lien racine entre le porc *Hazir* et le retour/repentance *Hazar*).
3. **Derash** (Interprétation Figurée) : Utilisera la littérature rabbinique et le Midrash pour tisser une leçon homilétique et morale.
4. **Sod** (Le Secret) : Analysera le texte à travers le prisme de la Kabbale (ex: la descente de l'âme dans les royaumes inférieurs pour élever les étincelles divines).

## Structure
- `SKILL.md` : Le méta-prompt qui orchestre l'analyse séquentielle et la synthèse finale.
- `references/` : Les agents spécialisés détaillant les méthodes pour chaque niveau.
  - `peshat.md` : L'Agent Philologue et Historien (Sens littéral).
  - `remez.md` : L'Agent Allégorique et Philosophique (L'Allusion / Le Portail).
  - `remez-gematria.md` : Le sous-agent gérant l'herméneutique alpha-numérique.
  - `remez-atbash.md` : Le sous-agent gérant la cryptographie par substitution.
  - `derash.md` : L'Agent Homilétique et Poétique (L'Interprétation Figurée / Midrash).
  - `sod.md` : L'Agent du Mystère, du Code et du Silence (Le Secret / Ésotérisme).
- `tools/` : Scripts de calcul déterministes.
  - `gematria.py` : Script Python garantissant une exactitude mathématique absolue pour les méthodes *Mispar Gadol*, *Mispar Sidouri*, *Mispar Katan*, et le décryptage *Atbash*.

## Open Gaps et Améliorations Futures (Open Gaps)

Les points suivants identifient les limites actuelles du skill et les axes d'amélioration potentiels :

### 1. Limites de l'Orthographe Hébraïque
L'agent utilise désormais un outil Python robuste (`tools/gematria.py`) qui élimine les hallucinations mathématiques du LLM. 
*   **Limite** : Le script dépend entièrement du mot hébreu que le LLM lui fournit en argument. Si le LLM fait une faute d'orthographe en extrayant un mot biblique rare (par exemple en ajoutant une voyelle matres lectionis qui n'est pas dans le texte massorétique), le calcul sera mathématiquement juste mais textuellement faux.
*   **Amélioration future** : Coupler le script avec une base de données ou un outil de vérification de l'orthographe du texte massorétique exact.

### 2. Précision et authenticité des citations
L'agent est conçu pour "simuler" l'approche des grands commentateurs (Rachi, Zohar, Maïmonide) et puise dans sa base de données interne pour citer le Midrash ou le Talmud. 
*   **Limite** : Bien qu'il restitue fidèlement l'esprit et la lettre des commentaires majeurs, il existe un risque mineur de paraphrase pour des commentaires obscurs.
*   **Amélioration future** : Connecter l'agent via API à la base de données de *Sefaria.org* pour qu'il extraie de véritables sources textuelles certifiées.

### 3. Gestion de la Cantillation (Ta'amim)
La gestion de textes hébreux avec ou sans points-voyelles (Nikudot) et signes de cantillation (Ta'amim) peut modifier l'analyse au niveau du Peshat.
*   **Amélioration future** : Ajouter des instructions spécifiques dans `peshat.md` pour forcer l'analyse de la cantillation qui sert souvent de ponctuation et de guide syntaxique dans l'exégèse classique.
