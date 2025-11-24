resource "aws_lambda_function" "institution_lambda" {
  function_name = var.lambda_function_name
  role          = aws_iam_role.lambda_role.arn
  runtime       = "python3.12"
  handler       = "lambda_function.lambda_handler"

  filename         = var.lambda_zip_path
  source_code_hash = filebase64sha256(var.lambda_zip_path)

  timeout = 15
  memory_size = 256

  environment {
    variables = {
      DYNAMODB_TABLE = aws_dynamodb_table.institutions.name
      EMAIL_FROM     = var.ses_email_from
      EMAIL_ADMIN    = var.ses_admin_email
    }
  }
}
