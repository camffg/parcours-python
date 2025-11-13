# custom_calendar.py

# Dictionnaire qui associe les numéros aux jours
day_dict = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

def day_from_number(day_number):
    """Retourne le jour correspondant à un numéro (1 à 7)."""
    return day_dict.get(day_number, None)  # renvoie None si le numéro n'existe pas

def day_to_number(day):
    """Retourne le numéro correspondant à un jour (Monday à Sunday)."""
    # Met en forme le texte pour éviter les erreurs de casse (ex: 'monday' → 'Monday')
    if not isinstance(day, str):
        return None
    day = day.strip().capitalize()
    # Cherche dans le dictionnaire inversé
    for number, name in day_dict.items():
        if name == day:
            return number
    return None  # si pas trouvé


# Exemple d'utilisation
if __name__ == "__main__":
    print(day_from_number(1))   # Monday
    print(day_from_number(5))   # Friday
    print(day_from_number(9))   # None
    print(day_to_number("Monday"))   # 1
    print(day_to_number("sunday"))   # 7
    print(day_to_number("funday"))   # None
