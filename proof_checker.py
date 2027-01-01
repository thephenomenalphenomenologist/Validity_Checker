
# Philosophical Proof Checker v0.1

# Define Modus Ponens
def modus_ponens(premise1, premise2):
    if len(premise1) == 3 and premise1[0] == "implies":
        P = premise1[1]
        Q = premise1[2]

        if premise2 == P:
            return Q

    return None


# Define Modus Tollens
def modus_tollens(premise1, premise2):
    if len(premise1) == 3 and premise1[0] == "implies":
        P = premise1[1]
        Q = premise1[2]

        if premise2 == ("not", Q):
            return ("not", P)

    return None


# Input premises and conclusion
A1 = ("implies", "P", "Q")
A2 = ("not", "Q")
conclusion = ("not", "P")
rule = "MT"


# Apply the selected inference rule
result = None

if rule == "MP":
    result = modus_ponens(A1, A2)

elif rule == "MT":
    result = modus_tollens(A1, A2)


# Verify the proof
print("PHILOSOPHICAL PROOF CHECKER")
print("---------------------------")
print("Premise 1:", A1)
print("Premise 2:", A2)
print("Conclusion:", conclusion)
print("Inference rule:", rule)

if result is None:
    print("INVALID: Inference rule cannot be applied.")

elif result == conclusion:
    print("VALID: Proof verified.")

else:
    print("INVALID: Conclusion does not follow by this rule.")
    print("Derived conclusion:", result)
