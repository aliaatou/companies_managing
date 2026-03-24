import json
import os
from sklearn.neighbors import KNeighborsClassifier

# ---- FONCTIONS ----

def load_companies():
    if os.path.exists("companies.json"):
        with open("companies.json", "r") as file:
            return json.load(file)
    else:
        return []

def add_companies(companies):
    name = input("Enter company name: ")
    turnover = float(input("Enter company turnover last year: "))
    clients = int(input("Enter number of clients: "))
    new = {"name": name, "turnover": turnover, "clients": clients}
    companies.append(new)
    return companies

def show_companies(companies):
    if len(companies) == 0:
        print("No companies found.")
        return
    for company in companies:
        print("---")
        print(f"Company name: {company['name']}")
        print(f"Company turnover: {company['turnover']}")
        print(f"Company clients: {company['clients']}")

def search_companies(companies):
    searched = input("Enter company name to search: ").lower()
    trouve = False
    for company in companies:
        if company['name'].lower() == searched:
            print("---")
            print(f"Company name: {company['name']}")
            print(f"Company turnover: {company['turnover']}")
            print(f"Company clients: {company['clients']}")
            trouve = True
    if not trouve:
        print("Company not found.")

def safeguard_companies(companies):
    with open("companies.json", "w") as file:
        json.dump(companies, file)

def predict_profitability(companies):
    # Données d'entraînement
    data = [[500], [5000], [50000], [100000], [500000], [1000000]]
    results = [0, 0, 0, 1, 1, 1]
    # 0 = not profitable  1 = profitable

    modele = KNeighborsClassifier(n_neighbors=3)
    modele.fit(data, results)

    name = input("Enter company name to predict: ")
    turnover = float(input("Enter turnover to predict: "))

    prediction = modele.predict([[turnover]])
    proba = modele.predict_proba([[turnover]])

    if prediction[0] == 1:
        print(f"{name} → Profitable ! (confidence: {round(proba[0][1]*100)}%)")
    else:
        print(f"{name} → Not profitable. (confidence: {round(proba[0][0]*100)}%)")

# ---- PROGRAMME PRINCIPAL ----

companies = load_companies()

while True:
    print("\n1. Show  2. Add  3. Search  4. Predict profitability  5. Quit")
    choix = int(input("Enter choice: "))

    if choix == 1:
        show_companies(companies)
    elif choix == 2:
        companies = add_companies(companies)
        safeguard_companies(companies)
        print("Company added!")
    elif choix == 3:
        search_companies(companies)
    elif choix == 4:
        predict_profitability(companies)
    elif choix == 5:
        print("Goodbye!")
        break