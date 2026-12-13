
variable "image_name" {
  description = "Name and tag of the application Docker image"
  type        = string
  default     = "student-management-terraform:latest"
}

variable "container_name" {
  description = "Name of the application container"
  type        = string
  default     = "student-management-terraform"
}

variable "external_port" {
  description = "Port exposed on the Windows host"
  type        = number
  default     = 5000
}

variable "docker_context" {
  description = "Path to the application Docker build context"
  type        = string
  default     = ".."
}
