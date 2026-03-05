def exchange_money(budget, exchange_rate):
    return budget / exchange_rate


print("=== Calculadora de Divisas para Viajeros ===")

origin_currency = input("¿Cuál es tu moneda actual? ")

target_currency = input("¿A qué moneda deseas convertir? ")

exchange_rate = float(input("¿Cuánto vale 1 " + target_currency + " en " + origin_currency + "? "))

budget = float(input("¿Cuánto dinero deseas convertir? "))

result = exchange_money(budget, exchange_rate)

print("\nResultado:")
print(budget, origin_currency, "Equivalen a", result, target_currency)