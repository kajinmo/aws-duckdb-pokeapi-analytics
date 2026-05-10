provider "aws" {
  region = var.aws_region
}

# 1. S3 Bucket (Bronze Layer / Raw Data)
resource "aws_s3_bucket" "datalake_bronze" {
  bucket = "${var.project_name}-bronze-layer"
  
  # WARNING: force_destroy = true allows Terraform to delete the bucket even if it has objects.
  # This is useful for portfolio/learning projects to ensure clean teardowns and avoid costs.
  force_destroy = true

  tags = {
    Environment = "Portfolio"
    Layer       = "Bronze"
  }
}

# 2. IAM Role for EC2
resource "aws_iam_role" "ec2_s3_role" {
  name = "${var.project_name}-ec2-s3-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "ec2.amazonaws.com"
        }
      }
    ]
  })
}

# 3. IAM Policy for S3 Access (Least Privilege)
resource "aws_iam_policy" "s3_access_policy" {
  name        = "${var.project_name}-s3-access-policy"
  description = "Allows EC2 instance to read/write to the S3 data lake"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:GetObject",
          "s3:PutObject",
          "s3:ListBucket"
        ]
        Resource = [
          aws_s3_bucket.datalake_bronze.arn,
          "${aws_s3_bucket.datalake_bronze.arn}/*"
        ]
      }
    ]
  })
}

# 4. Attach Policy to Role
resource "aws_iam_role_policy_attachment" "ec2_s3_role_attach" {
  role       = aws_iam_role.ec2_s3_role.name
  policy_arn = aws_iam_policy.s3_access_policy.arn
}

# 5. IAM Instance Profile (Required to attach Role to EC2)
resource "aws_iam_instance_profile" "ec2_profile" {
  name = "${var.project_name}-ec2-profile"
  role = aws_iam_role.ec2_s3_role.name
}

# 6. Security Group (Firewall)
resource "aws_security_group" "streamlit_sg" {
  name        = "${var.project_name}-streamlit-sg"
  description = "Allow SSH and Streamlit inbound traffic"

  ingress {
    description = "SSH from anywhere"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    description = "Streamlit from anywhere"
    from_port   = 8501
    to_port     = 8501
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# 7. Get the latest Amazon Linux 2023 AMI
data "aws_ami" "amazon_linux_2023" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }
}

# 8. EC2 Instance (Analytics Server)
resource "aws_instance" "analytics_server" {
  ami           = data.aws_ami.amazon_linux_2023.id
  instance_type = "t2.micro" # Free Tier eligible

  iam_instance_profile   = aws_iam_instance_profile.ec2_profile.name
  vpc_security_group_ids = [aws_security_group.streamlit_sg.id]

  # Note: A key_name is required if you want to SSH into the machine. 
  # You must create this key pair manually in the AWS Console first or define it via variable.

  tags = {
    Name = "${var.project_name}-analytics-server"
  }
}
