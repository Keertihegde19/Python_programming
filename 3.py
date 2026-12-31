participants = input("Enter initial participants: ").split()

new_name = input("Enter participant to add: ")
participants.append(new_name)

remove_name = input("Enter participant to remove: ")
participants.remove(remove_name)

print("Updated List:", participants)


event_name, event_time, prize_money = input(
    "Enter event name, time, and prize: "
).split()

event = (event_name, event_time, int(prize_money))

name, time, prize = event

print(f"Event: {name} at {time}, Prize: Rs {prize}")



coding = set(input("Enter coding participants: ").split())
gaming = set(input("Enter gaming participants: ").split())

print("In Both Events (Intersection):", coding & gaming)
print("All Participants (Union):", coding | gaming)

scores = {}

scores["Asha"] = {}
scores["Asha"]["Round 1"], scores["Asha"]["Round 2"] = map(
    int, input("Enter Asha Round 1 and Round 2 scores: ").split()
)

scores["Kiran"] = {}
scores["Kiran"]["Round 1"], scores["Kiran"]["Round 2"] = map(
    int, input("Enter Kiran Round 1 and Round 2 scores: ").split()
)

print("Asha's Round 2 Score:", scores["Asha"]["Round 2"])