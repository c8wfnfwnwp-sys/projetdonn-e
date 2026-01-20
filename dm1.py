# moyenne
def moyenne(liste):
    """
    Calcule la moyenne d'une liste de nombres
    :param liste: liste de valeurs numériques
    :return: moyenne
    """
    return sum(liste) / len(liste)




# variance
def variance(liste):
    """
    Calcule la variance d'une liste de nombres
    :param liste: liste de valeurs numériques
    :return: variance
    """
    m = moyenne(liste)
    return sum((x - m) ** 2 for x in liste) / len(liste)



# ecart type
import math

def ecart_type(liste):
    """
    Calcule l'écart-type (sigma) d'une liste de nombres
    :param liste: liste de valeurs numériques
    :return: écart-type
    """
    return math.sqrt(variance(liste))




# covariance entre deux listes de nombres.
def covariance(liste1, liste2):
    """
    Calcule la covariance entre deux listes de nombres
    :param liste1: première liste
    :param liste2: deuxième liste
    :return: covariance
    """
    m1 = moyenne(liste1)
    m2 = moyenne(liste2)
    n = len(liste1)

    return sum((liste1[i] - m1) * (liste2[i] - m2) for i in range(n)) / n



# coefficient de corrélation entre deux listes de nombres.
def correlation(liste1, liste2):
    """
    Calcule le coefficient de corrélation entre deux listes
    :param liste1: première liste
    :param liste2: deuxième liste
    :return: coefficient de corrélation
    """
    return covariance(liste1, liste2) / (ecart_type(liste1) * ecart_type(liste2))




#  matrice de corrélation (de taille NxN) entre N listes de nombres.
def matrice_correlation(listes):
    """
    Calcule la matrice de corrélation entre N listes
    :param listes: liste contenant N listes de valeurs
    :return: matrice NxN (liste de listes)
    """
    n = len(listes)
    matrice = []

    for i in range(n):
        ligne = []
        for j in range(n):
            ligne.append(correlation(listes[i], listes[j]))
        matrice.append(ligne)

    return matrice









#  représenter graphiquement (par une courbe) l'évolution dúne grandeur
import matplotlib.pyplot as plt

def courbe_evolution(x, y, titre, xlabel, ylabel):
    """
    Affiche l'évolution d'une grandeur sous forme de courbe
    """
    plt.plot(x, y)
    plt.title(titre)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.show()








# représenter graphiquement (par une heatmap) les corrélations entre N listes de nombres.
import matplotlib.pyplot as plt

def heatmap_correlation(matrice, labels):
    """
    Affiche une heatmap des corrélations
    """
    plt.imshow(matrice)
    plt.colorbar()
    plt.xticks(range(len(labels)), labels)
    plt.yticks(range(len(labels)), labels)
    plt.title("Matrice de corrélation")
    plt.show()




