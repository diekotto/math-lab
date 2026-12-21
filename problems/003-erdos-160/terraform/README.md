# Infraestructura de la partida 003

La carpeta `terraform/` reúne la infraestructura de la partida y los scripts para operarla. El barrido de 79 usa EC2, VPC, S3, IAM, SSM y EventBridge Scheduler.

Preparado en local el 21 de diciembre de 2026. La partida sigue en pausa. Sin despliegue ni gastos autorizados. [Presupuesto y límites](../review/2026-12-21-ec2.md).

Se usa Irlanda, Linux ARM64 y [Hpc7g.16xlarge](https://docs.aws.amazon.com/ec2/latest/instancetypes/hpc.html) bajo demanda. Cada máquina tiene 64 núcleos. El precio de referencia es 1,8059 USD/h por máquina. Se añaden IPv4 pública, disco, S3, otros servicios e impuestos según uso. Los tiempos de terminación pueden variar.

| Opción | machines | minutes | Cómputo previsto |
|---|---:|---:|---:|
| Ensayo predeterminado | 1 | 10 | 0,30 USD |
| Ensayo conjunto | 6 | 10 | 1,81 USD |
| Barrido | 6 | 1440 | 260,05 USD |

## Comprobación local sin cuenta AWS

Desde esta carpeta, con Terraform ≥ 1.9, Python ≥ 3.9 y C++20. La primera orden descarga el [proveedor AWS 6.75.0](https://registry.terraform.io/providers/hashicorp/aws/6.75.0/docs/resources/instance) fijado en el fichero de bloqueo. Las pruebas usan un proveedor simulado.

```bash
terraform init -backend=false
./comprobar.sh 53
```

Sin el argumento 53 se omite el control largo. Los controles comparan rutas interrumpidas y reanudadas con recorridos completos, simulan guardar y recuperar la cola en S3 y rechazan una lista monocroma. Con seis particiones y parámetros 19, 2, 1 e inversión se obtuvieron estos resultados.

| Caso | Nodos | Clases |
|---|---:|---:|
| 33 con cinco colores | 96 974 | 180 |
| 34 con cinco colores | 95 640 | 28 |
| 53 con seis colores | 246 163 909 | 99 |

Las 99 clases coinciden una a una con el [catálogo](../proofs/seis.md). Para reproducir el recuento de 53 sin dividir el árbol se puede ejecutar lo siguiente.

```bash
c++ -O3 -std=c++20 -DESTIMAR ../experiments/desigualdades.cpp -o runs/estimar
printf '19 2 1 1\n' | runs/estimar 53 6 1 113314 0
```

## Planificar y lanzar solo con autorización

Usar AWS CLI v2 y el mismo perfil en toda la sesión. Guardar el estado local de Terraform hasta retirar los recursos. Se necesitan permisos de EC2, VPC, lectura del parámetro público de SSM, S3, IAM incluido PassRole y EventBridge Scheduler. Revisar la [cuota regional HPC](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-quotas.html) y descontar el consumo existente. Hacen falta 64 o 384 vCPU libres. Terraform elige una zona que ofrece el tipo, sin reserva de capacidad.

```bash
aws service-quotas list-service-quotas --region eu-west-1 --service-code ec2 \
  --query "Quotas[?QuotaName=='Running On-Demand HPC instances'].[QuotaName,Value]" --output table
terraform plan
```

Por defecto se prepara una máquina. Para otro escenario crear antes del plan un fichero local `escenario.auto.tfvars` con los valores de la tabla, por ejemplo para medir las seis máquinas juntas.

```hcl
machines = 6
minutes  = 10
```

Revisar el coste, la cuenta y la región. Esta orden solicita confirmación y genera gasto al aceptar.

```bash
terraform apply
```

Se crea una VPC propia con salida HTTPS, sin puertos entrantes ni SSH. La [AMI estándar de Amazon Linux 2023](https://docs.aws.amazon.com/linux/al2023/ug/ec2.html) usa IMDSv2. Las máquinas descargan cinco fuentes del bucket privado, verifican sus sumas SHA-256, compilan y trabajan sin mantener abierto el Mac. Los permisos del proceso de búsqueda se limitan al bucket. La aplicación programa el apagado local y Terraform crea una orden de [terminación externa](https://docs.aws.amazon.com/scheduler/latest/UserGuide/managing-targets-universal.html) por instancia según su hora de lanzamiento.

**Si falla o se interrumpe el despliegue**, comprobar enseguida en EC2 las instancias etiquetadas con Name que empiece por `erdos79-` de esta ejecución. Confirmar sus temporizadores o terminarlas manualmente por ID. Un fallo anterior al arranque y a la creación del programador puede dejar máquinas encendidas. Ninguno de los dos controles garantiza un tope de factura.

## Leer, reanudar y retirar

```bash
terraform output instances
python3 recoger.py
```

El segundo comando descarga las colas y registros en `runs/<bucket>/`, informa de máquinas ausentes y comprueba los posibles testigos. Los registros finales se suben al apagar. El ensayo reserva 90 segundos para finalizar y descuenta el tiempo desde el arranque. La suma de ritmos medios sirve para proyectar el coste. Para el objetivo de 20 horas útiles se buscan unos 406 millones de nodos/s en conjunto. Hay que medir la flota antes de comprometer un día.

Cada máquina reconstruye las 114 807 rutas a profundidad 12 y toma aquellas cuyo índice módulo el número de máquinas le corresponde. Solo la primera contabiliza los 35 834 nodos superiores. Cada ruta fija las elecciones de color y se reproduce con el mismo orden y las mismas podas de [la estimación](../review/2026-12-21-coste.md). Tras 16 millones de visitas por lote el programa devuelve las ramas sin explorar. Se reparten entre los núcleos locales, sin transferencia de carga entre máquinas.

Cada máquina guarda periódicamente en S3 una cola completa, incluidos los lotes aún sin contabilizar, con intervalo objetivo de 45 segundos. Si aparece una lista válida, se escribe `testigo.txt`. El resto la detecta al consultar S3 y termina tras cerrar los lotes en curso. Agotar todas las colas exigiría aún auditar la cobertura y las podas para defender una respuesta negativa.

**Reanudar cuesta dinero.** Solo con nueva autorización, tras comprobar la terminación de los procesos anteriores, mantener el mismo estado, código, bucket y número de máquinas. Revisar de nuevo el plan antes de aplicar. Se recrearán las instancias terminadas con un nuevo plazo y se leerá el último guardado. Para cambiar el tamaño de la flota, retirar primero el escenario y empezar desde cero. Evitar dos despliegues concurrentes con el mismo estado.

Para cerrar definitivamente, revisar primero la descarga. El script espera la terminación de las instancias, pide confirmar el bucket, mueve los resultados de S3 a `runs/<bucket>/archivo/` y propone destruir los recursos restantes. Si se ha retrasado la retirada y AWS ya no reconoce los ID, verificar manualmente la terminación antes de mover los objetos. El bucket no permite destrucción con objetos pendientes. Conservar una copia privada del archivo local, que Git ignora.

```bash
./retirar.sh
terraform state list
```

Confirmar que el estado queda vacío y quitar la configuración local del escenario antes del siguiente ensayo.
