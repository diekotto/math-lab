mock_provider "aws" {
  mock_data "aws_instance" {
    defaults = { launch_time = "2026-12-21T07:00:00Z" }
  }
  mock_data "aws_ec2_instance_type_offerings" {
    defaults = { locations = ["eu-west-1b"] }
  }
  mock_data "aws_ssm_parameter" {
    defaults = { value = "ami-0123456789abcdef0" }
  }
  mock_data "aws_caller_identity" {
    defaults = { account_id = "123456789012" }
  }
  mock_resource "aws_s3_bucket" {
    defaults = { id = "erdos79-test", arn = "arn:aws:s3:::erdos79-test" }
  }
  mock_resource "aws_instance" {
    defaults = { arn = "arn:aws:ec2:eu-west-1:123456789012:instance/i-0123456789abcdef0" }
  }
  mock_resource "aws_iam_role" {
    defaults = { arn = "arn:aws:iam::123456789012:role/erdos79-test" }
  }
}

run "pilot" {
  command = apply
  assert {
    condition = (
      output.budget.compute_usd == "0.30" && length(output.instances) == 1 &&
      aws_instance.worker[0].instance_type == "hpc7g.16xlarge" &&
      aws_instance.worker[0].metadata_options[0].http_tokens == "required" &&
      aws_instance.worker[0].instance_initiated_shutdown_behavior == "terminate" &&
      aws_scheduler_schedule.shutdown[0].schedule_expression == "at(2026-12-21T07:10:00)" &&
      strcontains(aws_instance.worker[0].user_data, "shutdown -P +10") &&
      aws_subnet.lab.availability_zone == "eu-west-1b" &&
      jsondecode(aws_scheduler_schedule.shutdown[0].target[0].input).InstanceIds[0] == output.instances[0]
    )
    error_message = "El ensayo debe usar un solo nodo y ambos mecanismos de apagado."
  }
}

run "fleet" {
  command = apply
  variables {
    machines = 6
    minutes  = 1440
  }
  assert {
    condition = (
      output.budget.compute_usd == "260.05" && output.budget.vcpus == 384 &&
      length(aws_scheduler_schedule.shutdown) == 6 &&
      alltrue([for s in aws_scheduler_schedule.shutdown : s.schedule_expression == "at(2026-12-22T07:00:00)"]) &&
      length(distinct(aws_instance.worker[*].user_data)) == 6
    )
    error_message = "Cada máquina debe tener un índice y una orden de apagado."
  }
}

run "reject" {
  command = plan
  variables {
    minutes = 1440
  }
  expect_failures = [var.minutes]
}
