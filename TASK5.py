weight = float(input("Weight (lbs): "))
destination = input("Destination (domestic/international): ").lower()
membership = input("Membership (standard/premium): ").lower()

base_cost = 10
total_cost = base_cost
details = f"Base ${base_cost}"

if weight > 20:
    total_cost += 5
    details += " + Overweight $5"
    
if destination == "international" and membership != "premium":
    total_cost *= 2
    details += ", International cost doubled"
elif destination == "international" and membership == "premium":
    details += ", International fee waived"

if membership == "premium":
    discount = total_cost * 0.20
    total_cost -= discount
    details += ", Premium 20% discount applied"

print(f"Final Shipping Cost: ${total_cost:.2f}")
print(f"(Details: {details}.)")

