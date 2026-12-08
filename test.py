vek = int(input("Zadej svůj věk: "))
obcan = input("Jsi obcan ČR? (ano/ne): ")
if vek >= 18 and obcan == "ano":
    print("Můžeš volit.")
else:
    print("Nemůžeš volit.")
