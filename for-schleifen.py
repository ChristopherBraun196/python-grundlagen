passwörter = ["abc123", "gehe1m", "test", "123456"]

for passwort in passwörter:
    print(passwort)
    if len(passwort) < 5:
        break
