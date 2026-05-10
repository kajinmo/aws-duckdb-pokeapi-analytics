output "ec2_public_ip" {
  description = "Public IP of the Analytics Server"
  value       = aws_instance.analytics_server.public_ip
}

output "s3_bucket_name" {
  description = "Name of the Bronze Layer S3 Bucket"
  value       = aws_s3_bucket.datalake_bronze.id
}
