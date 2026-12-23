#!/bin/bash
set -e
exec > /var/log/user_data.log 2>&1

# 1. Update the system and install Docker
sudo dnf update -y
sudo dnf install -y docker
systemctl start docker
systemctl enable docker

# 2. Log the EC2 instance into ECR (using the instance's IAM role permissions)
aws ecr get-login-password --region="${aws_region}" | docker login --username AWS --password-stdin 222758971081.dkr.ecr.${aws_region}.amazonaws.com

# 3. Pull and run your application container
docker pull 222758971081.dkr.ecr.${aws_region}.amazonaws.com/roman-app:latest
docker run -d --restart unless-stopped -p 80:5000 222758971081.dkr.ecr.${aws_region}.amazonaws.com/roman-app:latest