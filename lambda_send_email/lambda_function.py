import json
import boto3
import smtplib
import ssl
from datetime import datetime
from zoneinfo import ZoneInfo
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from uuid import uuid4

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("Institutions")

SECRET_NAME = "solidario_mais/email"
secrets_client = boto3.client("secretsmanager")

def load_email_credentials():
    """Carrega EMAIL_USER e EMAIL_PASS do Secrets Manager"""
    secret_value = secrets_client.get_secret_value(SecretId=SECRET_NAME)
    creds = json.loads(secret_value["SecretString"])

    return creds["EMAIL_USER"], creds["EMAIL_PASS"]


def send_email(to_email, subject, html_body):
    email_user, email_pass = load_email_credentials()

    msg = MIMEMultipart("alternative")
    msg["From"] = email_user
    msg["To"] = to_email
    msg["Subject"] = subject

    msg.attach(MIMEText(html_body, "html"))

    context = ssl.create_default_context()

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(email_user, email_pass)
            server.sendmail(email_user, to_email, msg.as_string())

        return True
    except Exception as e:
        print("Erro ao enviar email:", str(e))
        raise e


def lambda_handler(event, context):
    print("Evento recebido:", event)

    body = json.loads(event.get("body", "{}"))

    name = body.get("name")
    cnpj = body.get("cnpj")
    description = body.get("description")
    address = body.get("address")
    phone = body.get("phone")
    email = body.get("email")

    if not name or not email:
        return {
            "statusCode": 400,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "*",
                "Access-Control-Allow-Methods": "*"
            },
            "body": json.dumps({"error": "name e email são obrigatórios"})
        }

    item = {
        "institution_id": uuid4().hex,
        "email": email,
        "name": name,
        "email": email,
        "cnpj": cnpj,
        "city": address,
        "phone": phone,
        "description": description,
        "created_at": datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat(),
    }

    table.put_item(Item=item)

    admin_body = f"""
        <h2>Nova instituição cadastrada</h2>
        <p><b>Nome:</b> {name}</p>
        <p><b>Email:</b> {email}</p>
        <p><b>Cidade:</b> {address}</p>
        <p><b>Telefone:</b> {phone}</p>
        <p><b>CNPJ:</b> {cnpj}</p>
        <p><b>Descrição:</b> {description}</p>
    """

    send_email("solidariomais@gmail.com", "Nova solicitação de cadastro", admin_body)

    confirmation_body = f"""
        <h2>Obrigado pelo cadastro!</h2>
        <p>Iremos analisar sua requisição para a instituição <b>{name}</b>.</p>
        <p>Nosso prazo é de até 3 dias úteis.</p>
        <p>Responderemos pelo email: solidariomais@gmail.com</p>
        <p>Atenciosamente,<br>Equipe Solidario Mais</p>
    """

    send_email(email, "Confirmação de cadastro", confirmation_body)

    return {
        "statusCode": 200,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "*",
            "Access-Control-Allow-Methods": "*"
        },
        "body": json.dumps({
            "message": "Cadastro enviado, salvo e emails enviados com sucesso.",
            "data": item
        })
    }
