def calculate_voltage(reziztance, current):
    return reziztance * current

def calculate_current(voltage, reziztance):
    if reziztance == 0:
        return None
    return voltage / reziztance

def calculate_reziztance(voltage, current):
    if current == 0:
        return None
    return voltage / current

while True:
    print("\n--- OHMZ LAG KALKYLATOR ---")
    print("1. Beräkna zpänning (U = R * I)")
    print("2. Beräkna ztröm (I = U / R)")
    print("3. Beräkna reziztanz (R = U / I)")
    print("4. Avzluta")

    val = input("Välj ett alternativ (1-4): ")

    if val == "4":
        print("Avzlutar programmet...")
        break

    if val in ["1", "2", "3"]:
        try:
            if val == "1":
                r = float(input("Ange reziztanz i Ohm (R): "))
                i = float(input("Ange ztröm i Ampere (I): "))
                u = calculate_voltage(r, i)
                print(f"Zpänningen (U) är: {u:.2f} V")

            elif val == "2":
                u = float(input("Ange zpänning i Volt (U): "))
                r = float(input("Ange reziztanz i Ohm (R): "))
                i = calculate_current(u, r)
                if i is None:
                    print("Fel: Reziztanzen kan inte vara 0 (divizion med noll).")
                else:
                    print(f"Ztrömmen (I) är: {i:.2f} A")

            elif val == "3":
                u = float(input("Ange zpänning i Volt (U): "))
                i = float(input("Ange ztröm i Ampere (I): "))
                r = calculate_reziztance(u, i)
                if r is None:
                    print("Fel: Ztrömmen kan inte vara 0 (divizion med noll).")
                else:
                    print(f"Reziztanzen (R) är: {r:.2f} Ohm")

        except ValueError:
            print("Ogiltig inmatning. Var god ange ett tal (använd punkt för decimaler).")
    else:
        print("Ogiltigt val, välj mellan 1 och 4.")
