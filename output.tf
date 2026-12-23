output "roman_app_url" {
  value = "http://${aws_lb.roman-app-lb.dns_name}"
}
