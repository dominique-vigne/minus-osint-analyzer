Python 3.13.2 (v3.13.2:4f8bb3947cf, Feb  4 2025, 11:51:10) [Clang 15.0.0 (clang-1500.3.9.4)] on darwin
Type "help", "copyright", "credits" or "license()" for more information.
import os
import json
import pandas as pd
import spacy
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt
from wordcloud import WordCloud

MAX_CARACTERES = 30000

nlp = spacy.load("fr_core_news_md")


# --------------------------------------------------
# LOGO ASCII
# --------------------------------------------------

def afficher_logo():

    logo = r"""

                     /\_/\  
                    / o o \  
                   (   "   )    
                    \~(*)~/     
                     - ^ -      
                  __/     \__
                 /  \     /  \
                /   /|   |\   \
               /___/ |___| \___\

        ███╗   ███╗██╗███╗   ██╗██╗   ██╗███████╗
        ████╗ ████║██║████╗  ██║██║   ██║██╔════╝
        ██╔████╔██║██║██╔██╗ ██║██║   ██║███████╗
        ██║╚██╔╝██║██║██║╚██╗██║██║   ██║╚════██║
        ██║ ╚═╝ ██║██║██║ ╚████║╚██████╔╝███████║
        ╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚══════╝

            OSINT TEXT ANALYZER
             "Sniffing the data"

    """

    print(logo)


# --------------------------------------------------
# CHARGEMENT DES TEXTES
# --------------------------------------------------

def charger_textes(dossier):

    textes = []
    noms = []

    for fichier in os.listdir(dossier):

        if fichier.endswith(".txt"):

            chemin = os.path.join(dossier, fichier)

            with open(chemin, "r", encoding="utf-8") as f:
                texte = f.read(MAX_CARACTERES)

            textes.append(texte)
            noms.append(fichier)

    return textes, noms


# --------------------------------------------------
# PREPROCESS NLP
# --------------------------------------------------

def preprocess(texte):

    doc = nlp(texte.lower())

    mots = []

    for token in doc:

        if (
            not token.is_stop
            and not token.is_punct
            and not token.is_space
            and token.is_alpha
        ):
            mots.append(token.lemma_)

    return mots, doc


# --------------------------------------------------
# STATISTIQUES
# --------------------------------------------------

def statistiques(mots, doc):

    total_mots = len(mots)
    uniques = len(set(mots))

    richesse = uniques / total_mots if total_mots > 0 else 0

    phrases = list(doc.sents)

    longueur_phrase = (
        sum(len(p) for p in phrases) / len(phrases)
        if phrases else 0
    )

    return {
        "total_mots": total_mots,
        "mots_uniques": uniques,
        "richesse_lexicale": richesse,
        "longueur_moyenne_phrase": longueur_phrase
    }


# --------------------------------------------------
# NGRAMS
# --------------------------------------------------

def extraire_ngrams(mots, n=2):

    ngrams = zip(*[mots[i:] for i in range(n)])

    expressions = [" ".join(gram) for gram in ngrams]

    return Counter(expressions).most_common(20)


# --------------------------------------------------
# FREQUENCE
# --------------------------------------------------

def frequence_mots(mots):

    return Counter(mots)


# --------------------------------------------------
# TFIDF
# --------------------------------------------------

def analyse_tfidf(textes):

    vectorizer = TfidfVectorizer(stop_words="french")

    tfidf = vectorizer.fit_transform(textes)

    mots = vectorizer.get_feature_names_out()

    scores = tfidf.sum(axis=0).A1

    data = list(zip(mots, scores))

    data.sort(key=lambda x: x[1], reverse=True)

    return data[:30]


# --------------------------------------------------
# GRAPHIQUE
# --------------------------------------------------

def graphique_frequence(compteur):

    top = compteur.most_common(20)

    mots = [x[0] for x in top]
    freqs = [x[1] for x in top]

    plt.figure(figsize=(12,6))
    plt.bar(mots, freqs)

    plt.xticks(rotation=45)

    plt.title("Top 20 mots")

    plt.tight_layout()

    plt.show()


# --------------------------------------------------
# WORDCLOUD
# --------------------------------------------------

def nuage_mots(compteur):

    wc = WordCloud(
        width=1000,
        height=500,
        background_color="white"
    )

    wc.generate_from_frequencies(dict(compteur))

    plt.figure(figsize=(12,6))
    plt.imshow(wc)

    plt.axis("off")

    plt.show()


# --------------------------------------------------
# EXPORT
# --------------------------------------------------

def export_csv(compteur):

    df = pd.DataFrame(compteur.items(), columns=["mot","frequence"])

    df.sort_values(
        "frequence",
        ascending=False
    ).to_csv(
        "frequences_minus.csv",
        index=False
    )


def export_json(resultats):

    with open(
        "analyse_minus.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            resultats,
            f,
            indent=4,
            ensure_ascii=False
        )


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    afficher_logo()

    print("Initialisation de l'analyseur OSINT...\n")

    dossier = input("Dossier contenant les fichiers txt : ")

    textes, noms = charger_textes(dossier)

    tous_mots = []
    analyse_docs = []

    for texte in textes:

        mots, doc = preprocess(texte)

        tous_mots.extend(mots)

        analyse_docs.append(" ".join(mots))

    compteur = frequence_mots(tous_mots)

    mots_doc, doc = preprocess(textes[0])

    stats = statistiques(mots_doc, doc)
... 
...     ngrams = extraire_ngrams(tous_mots)
... 
...     tfidf = analyse_tfidf(analyse_docs)
... 
...     print("\nSTATISTIQUES")
...     print(stats)
... 
...     print("\nTOP 20 MOTS")
...     print(compteur.most_common(20))
... 
...     print("\nTOP EXPRESSIONS")
...     print(ngrams)
... 
...     print("\nTOP TFIDF")
...     print(tfidf)
... 
...     graphique_frequence(compteur)
... 
...     nuage_mots(compteur)
... 
...     export_csv(compteur)
... 
...     resultats = {
...         "statistiques": stats,
...         "top_mots": compteur.most_common(50),
...         "expressions": ngrams,
...         "tfidf": tfidf
...     }
... 
...     export_json(resultats)
... 
...     print("\nAnalyse terminée.")
...     print("Résultats exportés :")
...     print("frequences_minus.csv")
...     print("analyse_minus.json")
... 
... 
... if __name__ == "__main__":
