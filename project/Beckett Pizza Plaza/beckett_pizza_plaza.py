print("Beckett Pizza Plaza 4-for-3 Offer")
print("=================================")

while True:
    try:
        p1 = float(input("Enter Price of Pizza #1: "))
        if p1 <= 0:
            print("Please enter a valid price!")
            continue

        p2 = float(input("Enter Price of Pizza #2: "))
        if p2 <= 0:
            print("Please enter a valid price!")
            continue

        p3 = float(input("Enter Price of Pizza #3: "))
        if p3 <= 0:
            print("Please enter a valid price!")
            continue

        p4 = float(input("Enter Price of Pizza #4: "))
        if p4 <= 0:
            print("Please enter a valid price!")
            continue

        break
    except:
        print("Please enter a valid price!")

original_total = p1 + p2 + p3 + p4
free_pizza = min(p1, p2, p3, p4)
discount_amount = free_pizza
final_total = original_total - discount_amount
discount_percent = (discount_amount / original_total) * 100

print("\nPrice Breakdown")
print("----------------")
print(f"Total price without discount: Rs.{original_total:.2f}")
print(f"Discount applied (cheapest pizza): Rs.{discount_amount:.2f}")
print(f"Final price to pay: Rs.{final_total:.2f}")
print(f"Discount received: {round(discount_percent)}%")
