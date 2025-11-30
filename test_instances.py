from UserInputValidator import UserInputValidator

validator1 = UserInputValidator()
validator2 = UserInputValidator()

values1 = ["1", "5", "-3", "hello"]
values2 = ["10", "0", "20", "abc"]

result1 = validator1.validate_positive_integers(values1)
result2 = validator2.validate_positive_integers(values2)

print("Validator 1:", result1)
print("Validator 2:", result2)
