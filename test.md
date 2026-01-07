# Test Cases for Phishing Detector

Here are some email examples you can copy and paste into the `predict.py` tool to test the model.

## 🔴 High Risk (Phishing) - Expected: >90%

**1. Classic Urgent Action**
```text
URGENT: Your account has been suspended. Click here to verify: http://bit.ly/secure-login
```

**2. Bank Security Alert**
```text
Dear customer, your bank account access is limited. Update info here: http://secure-banking.com
```

**3. Lottery Winner**
```text
You have won a lottery! Claim your prize of $50,000 now! Reply to this email immediately.
```

**4. Fake HR Policy**
```text
HR: Please review the attached document for the new employee policy. Click http://bit.ly/hr-policy
```

**5. IT Server Migration**
```text
Internal: Please change your password immediately. Server migration in progress. http://it-support.net
```

---

## 🟢 Low Risk (Legitimate) - Expected: <10%

**1. Meeting Request**
```text
Hey, are we still on for the meeting at 2:00 PM? Let me know.
```

**2. Project Files**
```text
Can you send me the files for the Q4 Sales project? I need them for the report.
```

**3. Social/Lunch**
```text
Team lunch is at 12:30 PM today at the cafeteria. See you there!
```

**4. Work Update**
```text
Project update: We are on track for the deadline next week. All tests passed.
```

**5. Personal**
```text
Happy Birthday! Hope you have a great day.
```

---

## 🔶 Complex / Tricky Cases

**1. Mixed Context (Phishing disguised as update)**
*Contains "Project update" (Safe) but asks to "Click" a link (Phishing pattern)*
```text
Project update: We are on track, but please review the attached invoice. Click http://bit.ly/invoice
```

**2. Urgent Meeting (Legitimate but bold)**
*Contains "URGENT" (Phishing trigger) but is about a meeting (Safe)*
```text
URGENT: We need to reschedule the meeting to 10:00 AM. Can you make it?
```

**3. Security Training (Legitimate)**
*Talks about "security" and "phishing" but is an internal announcement*
```text
Reminder: Mandatory security training on phishing awareness is tomorrow at 2:00 PM.
```
