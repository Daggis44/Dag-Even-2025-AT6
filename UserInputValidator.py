class UserInputValidator:
    def validate_positive_integers(self, values):
        valid_list = []
        for v in values:
            if v.isdigit() and int(v) > 0:
                valid_list.append(int(v))
        return valid_list
