# Secure Coding Review — Task 3

## Application: vulnerable_app.py
Language: Python

---

### Vulnerability 1: Hardcoded passwords
- **Description:** Passwords are stored directly in the code.
- **Severity:** High
- **Recommendation:** Store passwords securely using hashed values or environment variables.

### Vulnerability 2: No password hashing
- **Description:** Plain-text password comparison is insecure.
- **Severity:** High
- **Recommendation:** Use bcrypt or hashlib to hash passwords.

### Vulnerability 3: Arbitrary file access
- **Description:** User input directly used in open() allows reading any file.
- **Severity:** Critical
- **Recommendation:** Validate file paths or restrict access to a safe folder.

### Vulnerability 4: No login attempt limit
- **Description:** Users can try unlimited passwords.
- **Severity:** Medium
- **Recommendation:** Implement rate limiting or lockout after 3 failed attempts.

### Vulnerability 5: No error handling
- **Description:** Program crashes if file does not exist.
- **Severity:** Low
- **Recommendation:** Add try/except to handle errors gracefully.



## General Recommendations
1. Never hardcode passwords or secrets in code.
2. Always hash and salt passwords.
3. Validate user input carefully.
4. Handle exceptions gracefully.
5. Limit login attempts to prevent brute-force attacks.
6. Keep libraries up to date.
7. Follow OWASP secure coding guidelines.
