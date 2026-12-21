variable "machines" {
  type    = number
  default = 1
  validation {
    condition     = contains([1, 6], var.machines)
    error_message = "Usa una máquina o las seis del presupuesto."
  }
}

variable "minutes" {
  type    = number
  default = 10
  validation {
    condition     = var.minutes == 10 || (var.machines == 6 && var.minutes == 1440)
    error_message = "El ensayo dura 10 minutos. Las 24 h requieren seis máquinas."
  }
}

locals {
  instance = "hpc7g.16xlarge"
  sources = {
    "desigualdades.cpp" = "${path.module}/../experiments/desigualdades.cpp"
    "estimar.h"         = "${path.module}/../experiments/estimar.h"
    "seis.py"           = "${path.module}/../experiments/seis.py"
    "ramas.cpp"         = "${path.module}/ramas.cpp"
    "buscar.py"         = "${path.module}/buscar.py"
  }
  hashes = { for name, file in local.sources : name => filesha256(file) }
  run    = "erdos79-${var.machines}-${substr(sha256(jsonencode(local.hashes)), 0, 12)}"
}

data "aws_ssm_parameter" "ami" {
  name = "/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-arm64"
}

data "aws_ec2_instance_type_offerings" "hpc" {
  location_type = "availability-zone"
  filter {
    name   = "instance-type"
    values = [local.instance]
  }
}

resource "aws_vpc" "lab" {
  cidr_block = "10.79.0.0/24"
  tags       = { Name = local.run }
}

resource "aws_subnet" "lab" {
  vpc_id            = aws_vpc.lab.id
  cidr_block        = aws_vpc.lab.cidr_block
  availability_zone = sort(data.aws_ec2_instance_type_offerings.hpc.locations)[0]
}

resource "aws_internet_gateway" "lab" {
  vpc_id = aws_vpc.lab.id
}

resource "aws_route" "out" {
  route_table_id         = aws_vpc.lab.main_route_table_id
  destination_cidr_block = "0.0.0.0/0"
  gateway_id             = aws_internet_gateway.lab.id
}

resource "aws_security_group" "lab" {
  vpc_id = aws_vpc.lab.id
  egress {
    protocol    = "tcp"
    from_port   = 443
    to_port     = 443
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_s3_bucket" "lab" {
  bucket_prefix = "${local.run}-"
  force_destroy = false
}

resource "aws_s3_bucket_public_access_block" "lab" {
  bucket                  = aws_s3_bucket.lab.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_object" "source" {
  for_each    = local.sources
  bucket      = aws_s3_bucket.lab.id
  key         = "src/${each.key}"
  source      = each.value
  source_hash = local.hashes[each.key]
  depends_on  = [aws_s3_bucket_public_access_block.lab]
}

resource "aws_instance" "worker" {
  count                                = var.machines
  instance_type                        = local.instance
  ami                                  = nonsensitive(data.aws_ssm_parameter.ami.value)
  subnet_id                            = aws_subnet.lab.id
  associate_public_ip_address          = true
  vpc_security_group_ids               = [aws_security_group.lab.id]
  iam_instance_profile                 = aws_iam_instance_profile.worker.name
  instance_initiated_shutdown_behavior = "terminate"
  user_data_replace_on_change          = true
  user_data = templatefile("${path.module}/boot.sh.tftpl", {
    bucket  = aws_s3_bucket.lab.id
    index   = count.index
    total   = var.machines
    minutes = var.minutes
    hashes  = local.hashes
  })
  metadata_options {
    http_tokens = "required"
  }
  root_block_device {
    encrypted             = true
    delete_on_termination = true
    volume_type           = "gp3"
    volume_size           = 12
  }
  tags       = { Name = "${local.run}-${count.index}" }
  depends_on = [aws_route.out, aws_s3_object.source, aws_iam_role_policy.worker]
}

output "bucket" {
  value = aws_s3_bucket.lab.id
}

output "instances" {
  value = aws_instance.worker[*].id
}

output "budget" {
  value = {
    minutes     = var.minutes
    vcpus       = var.machines * 64
    compute_usd = format("%.2f", var.machines * 1.8059 * var.minutes / 60)
  }
}
