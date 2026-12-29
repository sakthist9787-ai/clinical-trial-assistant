from agent import app

# question, expected tool, text that must appear in the final answer
TESTS = [
    ("An ABC-101 participant came for Visit 2 on Day 19. Is it a deviation?", "check_visit_window", "Day 19 is OUTSIDE"),
    ("A DEF-202 participant came for Visit 2 on Day 32. Is that okay?", "check_visit_window", "Day 32 is WITHIN"),
    ("GHI-303 Visit 3 happened on Day 20. Was that allowed?", "check_visit_window", "Day 20 is OUTSIDE"),
    ("Can night shift workers join DEF-202?", "search_protocol", "Night shift workers cannot join"),
    ("What ages can join ABC-101?", "search_protocol", "18 to 60"),
    ("How soon must a GHI-303 deviation be reported?", "search_protocol", "3 business days"),
    ("When is Visit 2 planned in GHI-303?", "either", "Visit 2 on Day 8"),
    ("What is the weather today?", None, "I can only answer"),
]

passed = 0
for question, expected, text in TESTS:
    result = app.invoke({"messages": [("user", question)]})
    calls = [c for m in result["messages"] for c in getattr(m, "tool_calls", [])]
    name = calls[0]["name"] if calls else None
    final = result["messages"][-1].content
    ok = expected in (name, "either") and text in final
    passed += ok
    print(f"\n{'PASS' if ok else 'FAIL'} - {question}")
    print("   Tool:", name, calls[0]["args"] if calls else "")
    print("   Answer:", final.replace("\n", " | "))

print(f"\nPassed {passed} of {len(TESTS)}")