#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export AWS_REGION=eu-west-1 AWS_DEFAULT_REGION=eu-west-1
bucket=$(terraform output -raw bucket)
[[ "$bucket" == erdos79-* ]]
ids=$(terraform output -json instances | python3 -c 'import json,sys; print(*json.load(sys.stdin))')
read -r -a instancias <<< "$ids"
aws ec2 wait instance-terminated --instance-ids "${instancias[@]}"
destino="runs/$bucket/archivo"
echo "Se trasladarán los resultados de S3 a $destino antes de destruir la infraestructura."
read -r -p "Escribe $bucket para continuar: " respuesta
[[ "$respuesta" == "$bucket" ]]
mkdir -p "$destino"
aws s3 mv "s3://$bucket/runs/" "$destino/" --recursive --no-progress
terraform destroy
