import pandas as pd
import random
import os

def generate_dataset(num_samples=3000):
    """Generates a synthetic dataset of phishing and legitimate emails."""
    
    phishing_templates = [
        "URGENT: Your account has been suspended. Click here to verify: {link}",
        "You have won a lottery! Claim your prize of ${amount} now! Reply to this email.",
        "Security Alert: Suspicious login attempt detected from {location}. Verify now: {link}",
        "Dear customer, your bank account access is limited. Update info here: {link}",
        "Final Notice: Unpaid invoice #{invoice_id} attached. Pay immediately to avoid legal action.",
        "HR: Please review the attached document for the new employee policy. Click {link}",
        "Netflix: Your payment failed. Update payment method to keep watching.",
        "Apple ID: Your account was locked for security reasons. Unlock at {link}",
        "PayPal: You sent a payment of ${amount} to {name}. If this wasn't you, click {link}",
        "Internal: Please change your password immediately. Server migration. {link}"
    ]

    legit_templates = [
        "Hey, are we still on for the meeting at {time}?",
        "Attached is the report you requested. Let me know if you have edits.",
        "Can you send me the files for the {project} project?",
        "Happy Birthday! Hope you have a great day.",
        "Reminder: Dentist appointment tomorrow at {time}.",
        "Team lunch is at 12:30 PM today at the cafeteria.",
        "Project update: We are on track for the deadline next week.",
        "FW: Meeting notes from today's sync.",
        "Invitation: Office holiday party on Friday.",
        "Question about the code review - can we discuss?"
    ]

    links = ["http://bit.ly/fake", "http://secure-login-fake.com", "http://update-info.net"]
    locations = ["Russia", "China", "Unknown IP", "New York"]
    amounts = ["1,000", "500", "10,000", "50"]
    times = ["2:00 PM", "10:00 AM", "4:30 PM"]
    projects = ["Apollo", "Zeus", "Migration", "Q4 Sales"]
    names = ["John Doe", "Jane Smith", "Support"]
    invoice_ids = ["9921", "1123", "5543"]

    data = []

    print(f"Generating {num_samples} samples...")
    for _ in range(num_samples):
        # 0 = Legitimate, 1 = Phishing
        label = random.choice([0, 1])
        
        if label == 1:
            template = random.choice(phishing_templates)
            text = template.format(
                link=random.choice(links),
                amount=random.choice(amounts),
                location=random.choice(locations),
                invoice_id=random.choice(invoice_ids),
                name=random.choice(names)
            )
        else:
            template = random.choice(legit_templates)
            text = template.format(
                time=random.choice(times),
                project=random.choice(projects)
            )
        
        data.append({"text": text, "label": label})

    df = pd.DataFrame(data)
    output_file = "dataset.csv"
    df.to_csv(output_file, index=False)
    print(f"Dataset saved to {output_file}")
    print(df.head())
    return output_file

if __name__ == "__main__":
    generate_dataset()
