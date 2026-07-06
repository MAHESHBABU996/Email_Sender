# Email_Sender
# Email Sender 📧

A simple Python script that sends an email using Gmail's SMTP server. The user enters the recipient's email address and the message content, and the script sends the email.

## Features

* Send emails using Gmail SMTP.
* Command-line interface.
* Simple and easy to understand.

## Requirements

* Python 3.x
* A Gmail account
* An App Password (recommended) if using Gmail with two-factor authentication

> This project uses only Python's standard library. No external packages are required.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/email-sender.git
```

2. Navigate to the project directory:

```bash
cd email-sender
```

## Usage

1. Open the script and replace:

   * `senderemail@gmail.com` with your Gmail address.
   * `'12345'` with your Gmail App Password.

2. Run the script:

```bash
python email_sender.py
```

3. Enter:

   * Recipient's email address
   * Email message

## Example

```text
Enter the Email of the Recipient:
example@gmail.com

Enter the Content of Mail:
Hello! This is a test email.
```

## Project Structure

```text
email-sender/
│── email_sender.py
│── README.md
└── .gitignore
```

## Notes

* For Gmail, use an **App Password** instead of your regular account password.
* Do not hard-code credentials in source code for real projects.
* Consider storing sensitive information in environment variables or a `.env` file.

## Future Improvements

* Add support for email subjects.
* Send HTML emails.
* Attach files.
* Read credentials from environment variables.
* Improve error handling and validation.

## License

This project is licensed under the MIT License.

