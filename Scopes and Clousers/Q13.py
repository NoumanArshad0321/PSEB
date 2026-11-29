def check_guesses(secret, guesses, max_tries=5):
    tries = 0

    for guess in guesses:
        tries = tries + 1

        if tries > max_tries:
            break

        if guess == secret:
            return "Won in " + str(tries) + " tries"

    return "Lost, the number was " + str(secret)


print(check_guesses(7, [3, 9, 7]))
print(check_guesses(7, [1, 2, 3, 4, 5, 7]))