# ==========================================
# KUBERNETES NAMESPACE
# ==========================================

apiVersion: v1

kind: Namespace

metadata:
  name: cloud-devops

---

# ==========================================
# APPLICATION CONFIGURATION
# ==========================================

apiVersion: v1

kind: ConfigMap

metadata:
  name: cloud-api-config

  namespace: cloud-devops

data:

  APP_ENV: "production"

  PORT: "8000"

  REDIS_HOST: "redis"

  REDIS_PORT: "6379"
