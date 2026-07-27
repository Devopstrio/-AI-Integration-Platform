# EKS High-Availability AI Integration Gateway Infrastructure Module
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

resource "aws_eks_node_group" "integration_gateway_nodes" {
  cluster_name    = var.cluster_name
  node_group_name = "ai-integration-gateway-nodes"
  node_role_arn   = var.node_role_arn
  subnet_ids      = var.subnet_ids

  instance_types = ["c6i.xlarge"] # CPU optimized for gateway routing & rate limiting

  scaling_config {
    desired_size = 3
    max_size     = 10
    min_size     = 2
  }
}
