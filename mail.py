import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_mail(workflow_name, repo_name):
    sender_email = os.getenv('SENDER_EMAIL')
    receiver_email = os.getenv('RECEIVER_EMAIL')
    sender_password = os.getenv('SENDER_PASSWORD')
    
    # Create the email content
    subject = f"Workflow {workflow_name} failed for repository {repo_name}"
    body = (
        f"The workflow {workflow_name} has failed for the repository {repo_name}. "
        f"Please check the log details.\n\n"
        f"More details:\nRun_ID: {os.getenv('WORKFLOW_RUN_ID')}\n"
        f"Repo: {repo_name}\nWorkflow: {workflow_name}"
    )
    
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    # Send the email
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()
        print("Email sent successfully")
    except Exception as e:
        print(f"Failed to send email: {e}")
        
send_mail(os.getenv('WORKFLOW_NAME'), os.getenv('REPO_NAME'))
