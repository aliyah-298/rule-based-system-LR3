import json
import operator
import streamlit as st

st.set_page_config(
    page_title="Scholarship Advisory System",
    layout="centered"
)

st.title("Scholarship Advisory Rule-Based System")
st.write(
 """
Lab Report 3 Introduction to Artificial Intelligence\n
Name : Aliyah Afifah binti Azril   |   Student ID : SD23006   |   Section : 02G
"""
)

# DEFAULT RULES
default_rules_json = """[
 {
  "name": "Top merit candidate",
  "priority": 100,
  "conditions": [
   ["cgpa", ">=", 3.7],
   ["co_curricular_score", ">=", 80],
   ["family_income", "<=", 8000],
   ["disciplinary_actions", "==", 0]
  ],
  "action": {
   "decision": "AWARD_FULL",
   "reason": "Excellent academic & co-curricular performance, with acceptable need"
  }
 },
 {
  "name": "Good candidate - partial scholarship",
  "priority": 80,
  "conditions": [
   ["cgpa", ">=", 3.3],
   ["co_curricular_score", ">=", 60],
   ["family_income", "<=", 12000],
   ["disciplinary_actions", "<=", 1]
  ],
  "action": {
   "decision": "AWARD_PARTIAL",
   "reason": "Good academic & involvement record with moderate need"
  }
 },
 {
  "name": "Need-based review",
  "priority": 70,
  "conditions": [
   ["cgpa", ">=", 2.5],
   ["family_income", "<=", 4000]
  ],
  "action": {
   "decision": "REVIEW",
   "reason": "High need but borderline academic score"
  }
 },
 {
  "name": "Low CGPA  not eligible",
  "priority": 95,
  "conditions": [
   ["cgpa", "<", 2.5]
  ],
  "action": {
   "decision": "REJECT",
   "reason": "CGPA below minimum scholarship requirement"
  }
 },
 {
  "name": "Serious disciplinary record",
  "priority": 90,
  "conditions": [
   ["disciplinary_actions", ">=", 2]
  ],
  "action": {
   "decision": "REJECT",
   "reason": "Too many disciplinary records"
  }
 }
]"""

# JSON EDITOR
st.sidebar.header("Rules (JSON Editor)")
rules_text = st.sidebar.text_area(
    "Edit Rules Below:",
    value=default_rules_json,
    height=450
)

try:
    rules = json.loads(rules_text)
    st.sidebar.success("Rules loaded successfully.")
except json.JSONDecodeError as e:
    st.sidebar.error(f"JSON Error: {e}")
    st.stop()

OPS = {
    "==": operator.eq,
    "!=": operator.ne,
    ">=": operator.ge,
    "<=": operator.le,
    ">": operator.gt,
    "<": operator.lt
}

def rule_matches(rule, facts):
    for cond in rule.get("conditions", []):
        field, op_str, value = cond
        if field not in facts:
            return False
        if op_str not in OPS:
            return False
        if not OPS[op_str](facts[field], value):
            return False
    return True

def evaluate_rules(facts, rules_list):
    sorted_rules = sorted(rules_list, key=lambda r: r["priority"], reverse=True)
    for rule in sorted_rules:
        if rule_matches(rule, facts):
            action = rule["action"]
            return action["decision"], action["reason"]
    return "NO_DECISION", "No rule matched the applicant profile."

# APPLICANT INPUT SECTION
st.subheader("Applicant Information")

col1, col2 = st.columns(2)

with col1:
    cgpa = st.number_input("CGPA", 0.0, 4.0, 3.5, step=0.01)
    family_income = st.number_input("Family Income (RM)", 0, 50000, 5000, step=100)
    co_score = st.number_input("Co-Curricular Score (0–100)", 0, 100, 70)

with col2:
    service_hours = st.number_input("Community Service Hours", 0, 1000, 10)
    semester = st.number_input("Current Semester", 1, 12, 3)
    disciplinary = st.number_input("Disciplinary Actions", 0, 10, 0)

facts = {
    "cgpa": cgpa,
    "family_income": family_income,
    "co_curricular_score": co_score,
    "community_service_hours": service_hours,
    "current_semester": semester,
    "disciplinary_actions": disciplinary
}

st.markdown("---")

# EVALUATION BUTTON
if st.button("Evaluate Scholarship Decision"):
    decision, reason = evaluate_rules(facts, rules)

    st.subheader("Scholarship Decision")
    st.write(f"**Decision:** `{decision}`")
    st.write(f"**Reason:** {reason}")

else:
    st.info("Fill in applicant details and click *Evaluate Scholarship Decision* for result.")
