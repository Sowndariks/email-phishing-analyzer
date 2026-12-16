import email

def check_domain(sender, reply_to):
    if sender != reply_to:
        return 30
    return 0

def check_urgency(subject):
    urgent_words = ["urgent", "suspended", "act now", "verify"]
    for urgent in urgent_words:
        if urgent in subject.lower():
            print("Found:", urgent)
            return 15
    return 0
def check_authentication(results):
    fail_words = ["spf=fail", "dkim=fail", "dmarc=fail"]
    for failed_word in fail_words:
        if failed_word in results.lower():
            print("Found:", failed_word)
            return 20
    return 0
def get_label(score):
    if score >= 61:
        return "Critical"
    elif score >= 31:
        return "Suspicious"
    else:
        return "Safe"

def get_domain(address):
    parts = address.split("@")
    return parts[1].lower().replace(">","")

def get_links(body):
    links = []
    words = body.split()
    for word in words:
      if word.startswith("http"):
       links.append(word)
    return links

def check_links(links, sender_domain):
    for link in links:
     pieces = link.split("/")
     domain = pieces[2].lower()
     if domain != sender_domain:
      return 25
    return 0

def read_email(filename):
    with  open(filename, "r") as file:
      text = file.read()
    msg = email.message_from_string(text)
    return msg

def get_motive(link_score, domain_score):
    if link_score > 0:
        return "The attacker likely wants to steal your credentials using a fake login page."
    elif domain_score > 0:
        return "The attacker likely wants you to reply for payment fraud or impersonation."
    return "No clear attacker motive found"

def get_tips(label):
    if label == "Critical":
        return ["Do not click any links",
                "Do not reply or send information",
                "Mark it as PHISHING!!"]
    elif label == "Suspicious":
        return ["Something suspicious, Mark it as PHISHING!!"]
    return  ["Don't worry looks, SAFE!!"]



# --- Call the functions at the bottom ---

msg = read_email("legit.eml")
auth_results = msg.get("Authentication-Results", "")

sender_address = msg["From"]
my_subject = msg.get("Subject", "no subject")
reply_to_address = msg.get("Reply-To", sender_address)

subject_line =  msg["Subject"]
body_text =  msg.get_payload()

# Extract the clean domains from the full email addresses using our new function

sender_domain = get_domain(sender_address)
reply_to_domain = get_domain(reply_to_address)

domain_score = check_domain(sender_domain, reply_to_domain)
urgency_score = check_urgency(subject_line)

result = get_links(body_text)

link_score = check_links(result, sender_domain)
auth_score = check_authentication(auth_results)

total_score = domain_score + urgency_score + link_score + auth_score
label = get_label(total_score)

headers =["spf=fail", "dkim=fail", "dmarc=fail"]
for header in headers:
    if header != msg.get("label"):
        print("")

    reasons = []
if domain_score > 0:
    reasons.append("Sender and reply-to domains do not match")
if urgency_score > 0:
    reasons.append("Warning! Phishing words found")
if link_score > 0:
   reasons.append("Link and sender domains do not match")
if auth_score > 0:
   reasons.append("SPF/DKIM/DMARC checks are failed")

print("Why this was flagged: ")

for reason in reasons:
   print("-", reason)
               

motive = get_motive(link_score, domain_score)




print("Score:", total_score)
print("Threat level:", label)
print(result)
print(link_score)
print("Likely motive: ", motive)

tips = get_tips(label)
print("What you should do:" )
for tip in tips:
    print("-", tip)
