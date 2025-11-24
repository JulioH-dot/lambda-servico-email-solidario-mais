resource "aws_dynamodb_table" "institutions" {
  name         = var.dynamodb_table_name
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "institution_id"

  attribute {
    name = "institution_id"
    type = "S"
  }

  tags = {
    Name = var.dynamodb_table_name
  }
}
