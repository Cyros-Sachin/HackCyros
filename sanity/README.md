# 🧩 Challenge: Sanity

**Category:** General
**Points:** 300

---

### 🔖 Challenge Description

> The admin left something behind.
Not in code. Not in commits.

Look where identities speak.

> Commits means Github ; Let's see Sachin's Github
> [https://github.com/Cyros-Sachin)

---

### 🧭 Initial Reconnaissance (aka "I clicked things")

* **Step 1 — Find the Github:** Open the Linkenin and found the Github.
* **Step 2 — Inspect Profile & pins:** Found Something unusal in the BIO.
* **Step 3 — Copy the payload:** Found this suspicious blob in the BIO:

  ```
  emVyb3toQWNrX0N5cm9TfQ==
  ```

---

### 🔍 Analysis & Enumeration (a.k.a. "this smells like Base64")

* **Observation:** The token’s charset and structure scream Base64. It’s the CTF equivalent of 'please decode me'.
* **Hypothesis:** Decoding with Base64 will reveal the flag.
* **Tools:** Terminal `echo` + `base64` — minimal dependencies, maximal swagger.

---

### ⚙️ Exploitation Process (the single-command flex)

1. **Approach:** Treat the string as Base64 and decode. If it’s garbled, pivot (but it wasn’t).
2. **Execution:** One terminal command to rule them all.
3. **Confirmation:** Output is a perfectly formatted flag — no weird symbols, no crying.

```bash
# decode like it’s 1999 and also 2025
echo "emVyb3toQWNrX0N5cm9TfQ==" | base64 -d
# -> zero{hAck_CyroS}
```

---

### 💻 Code / Script Used

```bash
echo "emVyb3t0aGlzX2lzX2FfZmxhZ30" | base64 -d
```

---

### 🏁 Flag

```
zero{hAck_CyroS}
```

---



