
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "4.7.0"
    }
  }
}

provider "docker" {
  host = "npipe:////.//pipe//docker_engine"
}

resource "docker_image" "student_app" {
  name         = var.image_name
  keep_locally = true
}

resource "docker_container" "student_app" {
  name  = var.container_name
  image = docker_image.student_app.image_id

  ports {
    internal = 5000
    external = var.external_port
  }

  restart = "unless-stopped"
}
