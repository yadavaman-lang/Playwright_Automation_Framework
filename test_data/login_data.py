
login_test_data = [

    # Positive test case
    ("Admin", "admin123", "success", 0),

    # Negative test cases
    ("WrongUser", "admin123", "invalid", 0),
    ("Admin", "wrong123", "invalid", 0),
    ("WrongUser", "wrong123", "invalid", 0),

    # Empty field test cases
    ("", "admin123", "required", 1),
    ("Admin", "", "required", 1),
    ("", "", "required", 2),

]
