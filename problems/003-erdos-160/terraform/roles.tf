resource "aws_iam_role" "worker" {
  name_prefix = "erdos79-worker-"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Action    = "sts:AssumeRole"
      Principal = { Service = "ec2.amazonaws.com" }
    }]
  })
}

resource "aws_iam_role_policy" "worker" {
  role = aws_iam_role.worker.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      { Effect = "Allow", Action = "s3:ListBucket", Resource = aws_s3_bucket.lab.arn },
      { Effect = "Allow", Action = "s3:GetObject", Resource = "${aws_s3_bucket.lab.arn}/src/*" },
      { Effect = "Allow", Action = ["s3:GetObject", "s3:PutObject"], Resource = "${aws_s3_bucket.lab.arn}/runs/*" }
    ]
  })
}

resource "aws_iam_instance_profile" "worker" {
  role = aws_iam_role.worker.name
}

data "aws_caller_identity" "current" {}

resource "aws_iam_role" "shutdown" {
  name_prefix = "erdos79-stop-"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Action    = "sts:AssumeRole"
      Principal = { Service = "scheduler.amazonaws.com" }
      Condition = { StringEquals = {
        "aws:SourceAccount" = data.aws_caller_identity.current.account_id
        "aws:SourceArn"     = "arn:aws:scheduler:eu-west-1:${data.aws_caller_identity.current.account_id}:schedule-group/default"
      } }
    }]
  })
}

resource "aws_iam_role_policy" "shutdown" {
  role = aws_iam_role.shutdown.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = "ec2:TerminateInstances"
      Resource = aws_instance.worker[*].arn
    }]
  })
}

data "aws_instance" "started" {
  count       = var.machines
  instance_id = aws_instance.worker[count.index].id
}

resource "aws_scheduler_schedule" "shutdown" {
  count               = var.machines
  name_prefix         = "erdos79-"
  schedule_expression = "at(${formatdate("YYYY-MM-DD'T'hh:mm:ss", timeadd(data.aws_instance.started[count.index].launch_time, "${var.minutes}m"))})"
  flexible_time_window {
    mode = "OFF"
  }
  target {
    arn      = "arn:aws:scheduler:::aws-sdk:ec2:terminateInstances"
    role_arn = aws_iam_role.shutdown.arn
    input    = jsonencode({ InstanceIds = [aws_instance.worker[count.index].id] })
  }
  depends_on = [aws_iam_role_policy.shutdown]
}
