import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import os

def send_downtime_report(
    recipient_email="test@email.com",
    smtp_server="my_server@email.com",
    smtp_port=587,  # Standard TLS port
    sender_email="reports@sst.com",
    subject="SST Downtimes",
    attachment_path="crushers_downtime_summary.csv"
):
    """
    Send the downtime report as an email attachment.
    
    Args:
        recipient_email: Email address of the recipient
        smtp_server: SMTP server address
        smtp_port: SMTP server port
        sender_email: Email address of the sender
        subject: Email subject
        attachment_path: Path to the CSV file to attach
    """
    # Create a multipart message
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject
    
    # Add body text
    body = """
    Dear Team,
    
    Please find attached the latest crushers downtime summary report.
    
    Best regards,
    SST Automated Reporting System
    """
    message.attach(MIMEText(body, "plain"))
    
    # Attach CSV file
    try:
        with open(attachment_path, "rb") as attachment:
            part = MIMEApplication(attachment.read(), Name=os.path.basename(attachment_path))
            part['Content-Disposition'] = f'attachment; filename="{os.path.basename(attachment_path)}"'
            message.attach(part)
    except FileNotFoundError:
        print(f"Warning: Attachment file '{attachment_path}' not found.")
    
    # Log attempt
    print(f"Attempting to send email to {recipient_email} with subject '{subject}'")
    
    try:
        # Connect to server (with dummy credentials for this example)
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Secure the connection
        
        # In a real scenario, you would use actual credentials
        # For this example, using placeholder values
        server.login("username", "password")
        
        # Send email
        server.send_message(message)
        server.quit()
        print("Email sent successfully!")
        return True
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
        return False


if __name__ == "__main__":
    # Example usage
    send_downtime_report(
        recipient_email="test@email.com",
        smtp_server="my_server@email.com", 
        smtp_port=587,  # Using standard TLS port
        sender_email="reports@sst.com",
        subject="SST Downtimes",
        attachment_path="crushers_downtime_summary.csv"
    )