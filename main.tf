terraform {
  required_version = ">= 1.6.0"
  required_providers { google = { source = "hashicorp/google", version = "~> 5.40" } }
}
provider "google" { project = var.project_id, region = var.region }
# Example GKE (uncomment & set vars)
# resource "google_container_cluster" "primary" {
#   name     = var.cluster_name
#   location = var.region
#   remove_default_node_pool = true
#   initial_node_count = 1
# }
# resource "google_container_node_pool" "default" {
#   cluster    = google_container_cluster.primary.name
#   location   = var.region
#   node_count = 2
#   node_config { machine_type = "e2-standard-2" }
# }
