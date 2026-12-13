
output "docker_image_id" {
  description = "Created Docker image ID"
  value       = docker_image.student_app.image_id
}

output "container_name" {
  description = "Created Docker container name"
  value       = docker_container.student_app.name
}

output "application_url" {
  description = "Student Management System URL"
  value       = "http://localhost:${var.external_port}"
}

output "container_id" {
  description = "Docker container ID"
  value       = docker_container.student_app.id
}
