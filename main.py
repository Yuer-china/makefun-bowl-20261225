line = "Whisk 200g cold Greek yogurt with 20g peanut butter and 10g honey, fold in 30g oats, crown with banana, frozen berries and crushed peanuts: creamy-crunchy protein bliss."
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
