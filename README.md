# ms-chao

Microservicio interno del proyecto final del curso de contenedores. Responde `chao` y solo se alcanza desde dentro del clúster: tiene Service pero no Route. Lo consume [ms-hola](https://github.com/Isaacbucheli/ms-hola-isaacbucheli).

| Endpoint | Respuesta |
|---|---|
| `GET /chao` | `chao` |
| `GET /live` | `ok` (liveness y readiness) |

Está escrito en Python con la librería estándar, sin dependencias.

## Probar en local

```bash
python -m unittest -v          # pruebas
PORT=8001 python main.py       # levanta el servicio en el puerto 8001
curl localhost:8001/chao       # -> chao
```

Con Docker:

```bash
docker build -t ms-chao .
docker run --rm -p 8001:8000 ms-chao
```

## Configuración

| Variable | Origen | Valor por defecto |
|---|---|---|
| `PORT` | ConfigMap `ms-chao-config` | `8000` |

## Despliegue (CI/CD)

Cada push a `main` corre [.github/workflows/ci-cd.yml](.github/workflows/ci-cd.yml):

1. **build**: corre las pruebas, construye la imagen y la sube a Docker Hub como `isaax33/ms-chao:<sha-del-commit>` (y `latest`).
2. **deploy**: instala `oc`, entra a OpenShift con la ServiceAccount `github-deployer`, escribe el SHA del commit en `k8s/deployment.yaml`, aplica `k8s/` y confirma la imagen con `oc set image`.

Secrets del repo (Settings → Secrets and variables → Actions):

| Secret | Valor |
|---|---|
| `DOCKERHUB_PAT` | Token de Docker Hub con permiso de lectura y escritura |
| `OPENSHIFT_SERVER` | URL de la API (`https://api....:6443`) |
| `OPENSHIFT_TOKEN` | Token de la ServiceAccount `github-deployer` |
| `OPENSHIFT_NAMESPACE` | Proyecto de OpenShift (`<usuario>-dev`) |

## Manifiestos (`k8s/`)

- `deployment.yaml`: sin `replicas` (las maneja el HPA), requests 50m/64Mi, limits 200m/128Mi, probes a `/live`, contenedor sin root y con disco de solo lectura.
- `service.yaml`: ClusterIP `ms-chao:8000`. Es el nombre que usa ms-hola en `CHAO_URL`.
- `hpa.yaml`: de 1 a 3 réplicas al 70 % de CPU.
- `configmap.yaml`: `PORT`.
