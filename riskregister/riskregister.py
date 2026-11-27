import json

starter_risks = [
    {"system": "customer_chatbot", "owner": "customer_service", "likely_hood": 4, "impact": 3},
    {"system": "cv_screening_tool", "owner": "hr", "likely_hood": 3, "impact": 5},

]

def load_risk():
    try:
        with open("risk.json", "r") as f:
            risks = json.load(f)
            print("Loaded saved register from risks.json")
            return risks
    except FileNotFoundError:
        return starter_risks

def save_risk(risks):    
    with open("risk.json","w") as f:
        json.dump(risks,f,indent=2)

# print(data[0]["system"])


def ask_rating(question):
    rating  = int(input("Enter the rating (1-5)"))
    while rating < 1 or rating  > 5:
        print("rating must be between 1 and 5 ")
        rating = int(input("Enter the rating(1-5)"))
    return(rating)




def risk_score(risk):
    return (risk["likely_hood"] * risk["impact"])


def risk_level(score):
    if score  >= 15:
        return("high")
    elif score >= 10:
        return("medium")
    else:
        return("low")


def count_levels(risks):
    counts = {"high": 0,"medium":0, "low":0}
    for risk in risks:
        level = risk_level(risk_score(risk))
        counts[level] += 1
    return counts 


def show_register(risks):
    print()
    print("------- AI Risk Register -------")
    print()
    for risk in risks:
        score = risk_score(risk)
        print(risk["system"], "|" , risk["owner"] ," | Score: ", score)
    

def high_risk(risks):
    high = []
    for risk in risks:
        if risk_score(risk) >= 15:
            high.apppend(risk["system"])


# _______________MAIN PROGRAM_______________
risks = load_risk()

show_register(risks)
print()
print("Summary: ", count_levels(risks))


high = [risk["system"] for risk in risks if risk_score(risk)>=15]
print(high)

answer =  input("Do you want to add an AI system?? (Y or N): ")

if answer.lower() == "y" or answer.lower() == "yes":
    name = input("System name: ") 
    owner = input("Enter owner: ")
    likely_hood = ask_rating("Enter Likely hood (1 - 5)")
    impact = ask_rating("Enter the impact(1-5)")
    risks.append({"system":name,"owner":owner,"likely_hood":likely_hood,"impact":impact})
    save_risk(risks)
    
    print(name,"added to risk register")
