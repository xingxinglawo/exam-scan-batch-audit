from scan import evaluate_demo,sample
actual=evaluate_demo()
assert actual==sample()["expected"],actual
print("PASS:",actual)
