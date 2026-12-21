def no_notes(amount):
    Q =  [2000, 500, 200, 100, 50, 20, 10]
    notes = 0
    for i in range(7):
        currency = Q[i]
        notes = amount // currency
        print("Notes of {} = {}, result={} X {} = {}".format(currency, notes, currency, notes, currency * notes))

        amount = amount % currency
        if amount == 0:
            break

amount = int(input("Enter Total Amount: "))
no_notes(amount)