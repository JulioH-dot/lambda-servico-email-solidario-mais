# Verifica um email no SES (requer confirmação manual do link que SES envia)
resource "aws_ses_email_identity" "from_identity" {
  email = var.ses_email_from
}

# Opcional: criar identidade para admin notificações (não obrigatório se for mesmo email)
resource "aws_ses_email_identity" "admin_identity" {
  email = var.ses_admin_email
}
