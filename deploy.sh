#!/bin/bash

# Зупиняємо скрипт при помилці
set -e

echo "=== 0. Очищення попереднього розгортання ==="
# Видаляємо всі деплойменти та сервіси, включаючи новий Viewer
kubectl delete deployment fastapi-deployment db-deployment viewer-deployment --ignore-not-found
kubectl delete service web-service db viewer-service --ignore-not-found

echo "Очікування видалення подів..."
kubectl wait --for=delete pod -l app=web --timeout=60s || echo "Поди API відсутні"
kubectl wait --for=delete pod -l app=viewer --timeout=60s || echo "Поди Viewer відсутні"

echo "=== 1. Збірка Docker-образів ==="
# Збираємо основний додаток
docker build -t my-fastapi-app:latest .
# Збираємо додаток для перегляду бази (Viewer)
docker build -t my-viewer-app:latest -f Dockerfile.viewer .

echo "=== 2. Створення локальної папки для бази даних (HostPath) ==="
sudo mkdir -p /run/desktop/mnt/host/c/k8s-data/postgres

echo "=== 3. Застосування конфігурацій (Secrets & ConfigMaps) ==="
kubectl apply -f postgres-secret.yaml
kubectl apply -f postgres-init-config.yaml
kubectl apply -f postgres-configmap.yaml

echo "=== 4. Налаштування сховища (PV & PVC) ==="
kubectl apply -f postgres-pv-pvc.yaml

echo "=== 5. Запуск інфраструктури бази даних ==="
kubectl apply -f postgres-deploy.yaml

echo "=== 6. Запуск прикладних сервісів (API та Viewer) ==="
# Розгортання FastAPI з Sidecar
kubectl apply -f fast-api.yaml
# Розгортання сервісу для візуалізації даних з hostPath
kubectl apply -f viewer-deploy.yaml

echo "=== 7. Очікування готовності всіх компонентів ==="
kubectl wait --for=condition=ready pod -l app=db --timeout=60s
kubectl wait --for=condition=ready pod -l app=web --timeout=60s
kubectl wait --for=condition=ready pod -l app=viewer --timeout=60s

echo "=== 8. Фінальний статус системи ==="
kubectl get pods
kubectl get svc

