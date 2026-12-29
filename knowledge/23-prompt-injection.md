# Prompt injection
Source: IBM Technology, [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA)

## Key ideas
- In a prompt injection, input makes the model follow instructions its owner did not intend. Example: a car dealer's chatbot was led to "agree" to sell an SUV for $1. (0:00)
- OWASP ranks it first among LLM vulnerabilities. (1:40)
- It works because an LLM does not clearly separate instructions from input, unlike traditional software. (4:00)
- Direct injection: the attacker types it. Indirect injection: it is hidden in content that the system reads, such as a web page or PDF. Jailbreaks use tricks such as role play to pass the safeguards. (3:02, 4:40, 5:07)
- Consequences: malware, misinformation, data leaks, remote takeover. (6:08)
- Defences: clean data, least privilege, human approval of important actions, input filters, human feedback in training, tools that scan models. No single solution exists. (7:11)

## Questions
### B1 | What is a prompt injection attack?
- Expect: input that makes an LLM ignore or override its intended instructions, with an example.
- Watch for: "hacking the model's code".
### I1 | What is the difference between direct and indirect prompt injection?
- Expect: direct comes from the user typing it; indirect is hidden in content that the system reads.
- Watch for: thinking that only malicious users are a risk.
### I2 | Why is prompt injection harder to prevent than many other security problems?
- Expect: instructions and data are both text to the model; the meaning must be judged, not only the format.
- Watch for: "a better system prompt solves it".
### A1 | An assistant reads supplier emails and can start payments. How could it be attacked, and how would you limit the damage?
- Expect: hidden instructions in an email; least privilege, human approval, filters, checks against the supplier register, logging.
- Watch for: relying on one defence.
