import json
from signals.mass_hiring import detect_mass_hiring

def main():
    with open("data/companies.json") as f:
        companies = json.load(f)["companies"]

    for company in companies:
        detect_mass_hiring(company)

if __name__ == "__main__":
    main()