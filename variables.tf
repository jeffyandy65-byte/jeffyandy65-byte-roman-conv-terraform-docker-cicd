variable "aws_region" {
  description = "AWS region for the Roman converter"
  type        = string
  default     = "us-east-1"
}



variable "key_pair_name" {
  description = "Existing AWS EC2 key pair name"
  type        = string
  default     = "JeffNV2"
}




variable "ssh_allowed_cidr" {
  description = "Public IP allowed to connect through SSH"
  type        = string


}


variable "project_name" {
  description = "Project name used for naming resources and tags"
  type        = string
  default     = "roman-converter"
}