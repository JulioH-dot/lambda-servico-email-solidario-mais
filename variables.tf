variable "aws_region" {
  type    = string
  default = "sa-east-1"
}

variable "lambda_zip_path" {
  type    = string
  default = "./lambda.zip" # caminho do zip gerado automaticamente
}

variable "lambda_function_name" {
  type    = string
  default = "institution_register"
}

variable "dynamodb_table_name" {
  type    = string
  default = "Institutions"
}

variable "ses_email_from" {
  type        = string
  description = "Email verificável no SES (ex: seu@dominio.com). Você precisa verificar este email no console SES."
  default     = "seu-email-verificado@dominio.com"
}

variable "ses_admin_email" {
  type    = string
  default = "seu-email@dominio.com"
}
