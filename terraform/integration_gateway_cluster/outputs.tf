output "node_group_arn" {
  description = "Integration Gateway Node Group ARN"
  value       = aws_eks_node_group.integration_gateway_nodes.arn
}
