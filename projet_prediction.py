# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 23:58:09 2025

@author: HP
"""
#importation de pandas
import pandas as pd
pd.options.mode.chained_assignment = None

#importation des données
data= pd.read_csv("data.csv")

#changer le nom des colonnes
data.columns= ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'target']

#suppresion des valeurs manquantes
data= data[data.ca != '?']
data= data[data.thal != '?']

#verification des valeurs manquantes
data.isnull().sum()

#verification des types de colonnes
data.dtypes

#recodage des modalités
data["sex"][data["sex"]== 0]= "Femme"
data["sex"][data["sex"]== 1]= "Homme"
data["cp"][data["cp"]== 1]= "Angine stable"
data["cp"][data["cp"]== 2]= "Angine instable"
data["cp"][data["cp"]== 3]= "Autres douleurs"
data["cp"][data["cp"]== 4]= "Asymptomatique"
data["fbs"][data["fbs"]== 0]= "Inférieur à 120 mg/dl"
data["fbs"][data["fbs"]== 1]= "Supérieur à 120 mg/dl"
data["restecg"][data["restecg"]== 0]= "Normal"
data["restecg"][data["restecg"]== 1]= "Anomalies"
data["restecg"][data["restecg"]== 2]= "Hypertrophie"
data["exang"][data["exang"]== 0]= "Non"
data["exang"][data["exang"]== 1]= "Oui"
data["slope"][data["slope"]== 1]= "En hausse"
data["slope"][data["slope"]== 2]= "Stable"
data["slope"][data["slope"]== 3]= "En baisse"
data["ca"][data["ca"]== "0.0"]= "Absence d'anomalie"
data["ca"][data["ca"]== "1.0"]= "Faible"
data["ca"][data["ca"]== "2.0"]= "Moyen"
data["ca"][data["ca"]== "3.0"]= "Elevé"
data["thal"][data["thal"]== "3.0"]= "Non"
data["thal"][data["thal"]== "6.0"]= "Thalasémie sous contrôle"
data["thal"][data["thal"]== "7.0"]= "Thalasémie instable"
data["target"][data["target"]== 0]= "Non"
data["target"][data["target"]== 1]= "Oui"
data["target"][data["target"]== 2]= "Oui"
data["target"][data["target"]== 3]= "Oui"
data["target"][data["target"]== 4]= "Oui"

#--------------------------------------------
#Statistiques descriptives
#--------------------------------------------

#Calcul des effectifs
target_effectifs= data.target.value_counts()
sex_effectifs = data.sex.value_counts()
data.cp.value_counts()
data.fbs.value_counts()

#calcul des fréquences (pourcentages)
target_pourcentages= data.target.value_counts(normalize = True).round(4).mul(100)
sex_pourcentages = data.sex.value_counts(normalize = True).round(4).mul(100)
data.cp.value_counts(normalize = True).round(4).mul(100)
data.fbs.value_counts(normalize = True).round(4).mul(100)

#Tableaux synthétiques (effectifs et pourcentages)
pd.concat([target_effectifs, target_pourcentages], axis=1, keys= ['Effectifs', 'Pourcentages (%)'], names= ["target"])
pd.concat([sex_effectifs, sex_pourcentages], axis=1, keys= ['Effectifs', 'Pourcentages (%)'], names= ["sex"])

def tableaux(variable, nom_variable):
    effectifs = variable.value_counts()
    pourcentages= variable.value_counts(normalize = True).round(4).mul(100)
    print(pd.concat([effectifs, pourcentages], axis=1, keys= ['Effectifs', 'Pourcentages (%)'], names= [nom_variable]))

#Application de la fonction pour calculer les effectifs et pourcentages dans un tableau    
tableaux(data.target, "Maladie")
tableaux(data.sex, "Sexe des patients")
tableaux(data.cp, "Douleurs thoraciques")
tableaux(data.fbs, "Glycémie à jeun")

#stistiques descriptives pour les variables quantitatives
print(data.age.describe().round(2))
print(data.trestbps.describe().round(2))
print(data.chol.describe().round(2))
print(data.thalach.describe().round(2))
print(data.oldpeak.describe().round(2))

#--------------------------------------------
#Statistiques univariées
#--------------------------------------------

import matplotlib.pyplot as plt
import seaborn as sns

# Choix du thème
sns.set_style("darkgrid")

# Création d'une fonction pour créer un diagramme à barres 
def diagramme_barres(variable, palette_couleurs, titre_graphique, titre_abcisses):
    sns.countplot(x = variable, data = data, palette = palette_couleurs, order = variable.value_counts(ascending = True).index)
    plt.title(titre_graphique, fontweight = "bold")
    plt.xlabel(titre_abcisses)
    plt.ylabel("Effectifs")
    plt.show()

# Application de la fonction
diagramme_barres(data.target, "bwr_r", "Répartition des patients selon la présence d'une maladie cardiovasculaire", "Présence d'une maladie cardiovasculaire")
diagramme_barres(data.sex, ("#2a9d8f", "#e9c46a"), "Répartition des patients selon le sexe", "Sexe")
diagramme_barres(data.cp, "YlOrRd_r", "Répartition des patients selon la présence d'une angine de poitrine", "Angine de poitrine")
diagramme_barres(data.fbs, "coolwarm_r", "Répartition des patients selon la glycémie à jeun", "Glycémie à jeun")

# Création d'une fonction pour créer un histogramme
def histogramme(variable, couleur, titre_graphique, titre_abcisse):
    sns.histplot(x = variable, data = data, bins = 9, kde = True, color = couleur)
    plt.title(titre_graphique, fontsize = 13, fontweight = "bold")
    plt.xlabel(titre_abcisse, fontsize = 12)
    plt.ylabel("Effectifs", fontsize = 12)
    plt.show()
    
# Application de la fonction
histogramme("age", "green", "Répartition des patients selon la variable Age", "Age")
histogramme("trestbps", "darkred", "Répartition des patients selon la tension artérielle au repos", "Tension artérielle au repos (mmHg)")
histogramme("chol", "goldenrod", "Répartition des patients selon le taux de cholestérol", "Cholestérol (mg/dl)")
histogramme("thalach", "rosybrown", "Répartition des patients selon la fréquence cardiaque \n maximale atteinte", "Fréquence cardiaque maximale atteinte")

# ---------------------------------------------------
#                 Graphiques bivariées
# ---------------------------------------------------

# Création d'une fonction pour créer un diagramme à barres croisées
def diagramme_barres_croisees(variable_x, variable_y, couleur, titre_legende, titre_graphique, titre_x):
    sns.countplot(x = variable_x, data = data, hue = variable_y, palette = couleur, order = variable_x.value_counts(ascending = True).index)
    plt.legend(title = titre_legende)
    plt.title(titre_graphique, fontsize = 13, fontweight = "bold")
    plt.xlabel(titre_x, fontsize = 12)
    plt.ylabel("Effectifs", fontsize = 12)
    plt.show()
    
# Application de la fonction
diagramme_barres_croisees(data.sex, data.target, "Set2", "Maladie cardiovasculaire", "Répartition des patients selon le sexe et la présence de \n maladie cardiovasculaire", "Sexe")
diagramme_barres_croisees(data.cp, data.target, "RdYlGn_r", "Maladie cardiovasculaire", "Répartition des patients selon la présence de douleurs thoraciques \n et la présence de maladie cardiovasculaire", "Sexe")
diagramme_barres_croisees(data.fbs, data.target, "Set1", "Maladie cardiovasculaire", "Répartition des patients selon la glycémie à jeun \n et la présence de maladie cardiovasculaire", "Glycémie à jeun")

# Création d'une fonction pour créer des boîtes à moustaches
def boites_moustaches(variable_x, variable_y, couleur, titre, titre_x, titre_y):
    sns.boxplot(x = variable_x, y = variable_y, data = data, palette = couleur)
    plt.title(titre, fontweight = "bold", fontsize = 15)
    plt.xlabel(titre_x, fontsize = 13)
    plt.ylabel(titre_y, fontsize = 13)
    plt.show()

# Application de la fonction
boites_moustaches(data.target, data.age, couleur = "seismic", titre = "Boîtes à moustaches de la population selon l'âge et la \n présence d'une maladie cardiovasculaire", titre_x = "Présence d'une maladie cardiovasculaire", titre_y = "Age")
boites_moustaches(data.target, data.trestbps, couleur = "seismic", titre = "Boîtes à moustaches de la population selon la tension artérielle au \n repos (mmHg) et la présence d'une maladie cardiovasculaire", titre_x = "Présence d'une maladie cardiovasculaire", titre_y = "Tension artérielle au repos (mmHg)")
boites_moustaches(data.target, data.chol, couleur = "seismic", titre = "Boîtes à moustaches de la population selon le taux de cholestérol \n (mg/dl) et la présence d'une maladie cardiovasculaire", titre_x = "Présence d'une maladie cardiovasculaire", titre_y = "Taux de cholestérol (mg/dl)")

# --------------------------------------------------
#                  Analyses bivariées
# --------------------------------------------------

# Effectifs conditionnels (variables qualitatives)
pd.crosstab(data.sex, data.target, margins = True)
pd.crosstab(data.cp, data.target, margins = True)
pd.crosstab(data.fbs, data.target, margins = True)

# Pourcentages conditionnels (variables qualitatives)
pd.crosstab(data.sex, data.target, normalize = 'index').round(4)*100
pd.crosstab(data.cp, data.target, normalize = 'index').round(4)*100
pd.crosstab(data.fbs, data.target, normalize = 'index').round(4)*100

# Moyennes conditionnelles (variables quantitatives)
data.pivot_table(values = "age", index = "target", aggfunc = "mean").round(2)
data.pivot_table(values = "trestbps", index = "target", aggfunc = "mean").round(2)
data.pivot_table(values = "chol", index = "target", aggfunc = "mean").round(2)

# --------------------------------------------------
#                   Tests statistiques
# --------------------------------------------------

# Test du Khi-2 d'indépendance (Khi-Deux, Chisq-test...)
# H0 : Les deux variables sont indépendantes (si p-value > 0,05)
# H1 : Les deux variables sont dependantes (si p-value < 0,05)
from scipy.stats import chi2_contingency
chi2_contingency(pd.crosstab(data.sex, data.target))[1] # p-value = 0.000002945 < 0.05
chi2_contingency(pd.crosstab(data.cp, data.target))[1] # p-value < 0.05
chi2_contingency(pd.crosstab(data.fbs, data.target))[1] # p-value > 0.05

# Test de Shapiro-Wilk
# H0 : L'échantillon suit une distribution normale (si p-value > 0,05)
# H1 : L'échantillon ne suit pas une distribution normale (si p-value < 0,05)
from scipy.stats import shapiro
shapiro(data[data["target"] == "Oui"].age) # H1
shapiro(data[data["target"] == "Oui"].trestbps) # H1
shapiro(data[data["target"] == "Oui"].chol) # H0

# Reformatage de la colonne target
data2 = data.copy(deep = True)
data2['target'][data2['target'] == "Non"] = 0
data2['target'][data2['target'] == "Oui"] = 1
data2['target'] = data2['target'].astype('int64')

# Test de Mann-Whitney (non-paramétrique)
# H0 : Il n'y a pas de différence significative entre la moyenne des deux variables (si p-value > 0,05)
# H1 : Il y a une différence significative entre la moyenne des deux variables (si p-value < 0,05)
from scipy.stats import mannwhitneyu
mannwhitneyu(data2.age, data2.target, alternative = "two-sided") # H1
mannwhitneyu(data2.trestbps, data2.target, alternative = "two-sided") # H1

# Test de Student (paramétrique)
# H0 : Il n'y a pas de différence significative entre la moyenne des deux variables (si p-value > 0,05)
# H1 : Il y a une différence significative entre la moyenne des deux variables (si p-value < 0,05)
from scipy.stats import ttest_ind
ttest_ind(data2.chol, data2.target) # H1

# -----------------------------------------------------------
#      Machine Learning (modèle de régression logistique)
# -----------------------------------------------------------

# Transformation des variables qualitatives en variables binaires
data3 = pd.get_dummies(data, drop_first = True)

# Changement du nom de la colonne target
data3 = data3.rename(columns = {"target_Oui" : "target"})
data3.head()

# Séparation du jeu de données en jeu d'entraînement et en jeu de test
from sklearn.model_selection import train_test_split
x = data3.iloc[:,0:20] # On sélectionne les variables explicatives
y = data3.target # On séléctionne la variable d'intérêt
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size = 0.2, random_state = 123)
# X_train contient les données pour l'entraînement
# X_test contient les données pour le test
# y_train et y_test contiennent uniquement la colonne target pour l'entraînement et le test

# Modèle de régression logistique
from sklearn.linear_model import LogisticRegression
RegressionLogistique = LogisticRegression(solver = "liblinear")
RegressionLogistique.fit(X_train, y_train)

# Réaliser des prédictions en utilisant le modèle
predictions = RegressionLogistique.predict(X_test)
comparaison = pd.DataFrame({"Valeurs réelles":y_test, "Valeurs prédites":predictions})
print("Pourcentage de bonnes prédictions : ", round(RegressionLogistique.score(X_test, y_test) * 100, 4))

# Matrice de confusion
from sklearn.metrics import confusion_matrix
import seaborn as sns

cm = confusion_matrix(y_test, predictions)

sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.xlabel("Valeurs prédites")
plt.ylabel("Valeurs réelles")
plt.title("Matrice de confusion")
plt.show()


# Courbe ROC
from sklearn.metrics import roc_auc_score
from sklearn.metrics import roc_curve
logit_roc_auc = roc_auc_score(y_test, RegressionLogistique.predict(X_test))
fpr, tpr, thresholds = roc_curve(y_test, RegressionLogistique.predict_proba(X_test)[:,1])
plt.figure()
plt.plot(fpr, tpr, label='Logistic Regression (area = %0.2f)' % logit_roc_auc)
plt.plot([0, 1], [0, 1],'r--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('Taux de faux positifs')
plt.ylabel('Taux de vrais positifs')
plt.title('Courbe ROC des prédictions de la modélisation', fontweight = "bold")
plt.legend(loc="lower right")
plt.show()

# Calcul de l'aire sous la courbe
from sklearn.metrics import auc
AireCourbe = auc(fpr, tpr)
print("L'aire sous la courbe est de :", AireCourbe.round(4))
