# Kubernetes Multi-Tier Application Assignment

## Repository

GitHub Repository:

https://github.com/hban1116/nagarro_assignment

---

## Docker Image

Docker Hub Image:

assignment16/home-api:v1

Docker Hub URL:

https://hub.docker.com/repository/docker/assignment16/home-api

---

## Service API URL

Ingress Endpoint:

http://api.local/employees

---

# Requirement Understanding

The objective of this assignment is to design, containerize, and deploy a multi-tier application on Kubernetes consisting of:

1. Service/API Tier
   - Exposes REST API endpoints
   - Fetches data from a backend database
   - Supports rolling updates
   - Supports self-healing
   - Supports horizontal autoscaling
   - Exposed externally through Ingress

2. Database Tier
   - Stores employee records
   - Persists data across pod restarts
   - Accessible only within the Kubernetes cluster
   - Automatically recovers after pod deletion

The solution must use Kubernetes best practices including Deployments, StatefulSets, ConfigMaps, Secrets, Persistent Volumes, and Ingress.

---

# Assumptions

- Local Kubernetes environment was created using Kind.
- Ingress-NGINX Controller was installed on the cluster.
- Metrics Server was installed for HPA functionality.
- PostgreSQL was selected as the database.
- FastAPI (Python) was selected as the API framework.
- Docker Hub was used as the container image registry.

---

# Solution Overview

## Architecture

Ingress → API Deployment → PostgreSQL StatefulSet → Persistent Volume

### Components

#### API Tier

- FastAPI application
- 4 replicas
- Exposed through Kubernetes Service
- Exposed externally through Ingress
- Uses ConfigMap for database configuration
- Uses Secret for database credentials
- Supports rolling updates
- Supports HPA

#### Database Tier

- PostgreSQL
- StatefulSet deployment
- Persistent Volume Claim
- Internal ClusterIP Service
- Stores employee data

---

# Kubernetes Objects Used

| Object | Purpose |
|----------|----------|
| Namespace | Logical isolation |
| Deployment | API tier deployment |
| ReplicaSet | Maintains desired API replicas |
| StatefulSet | Database deployment |
| Service | Internal service discovery |
| ConfigMap | Database configuration |
| Secret | Database credentials |
| Ingress | External access |
| HPA | Autoscaling |
| PVC | Persistent storage |

---

# Application Endpoints

## Health Check

```http
GET /
```

Response:

```json
{
  "status": "healthy"
}
```

## Employee Records

```http
GET /employees
```

Returns all employee records from PostgreSQL.

---

# Data Persistence Demonstration

The PostgreSQL database is deployed as a StatefulSet with persistent storage.

Verification performed:

1. Inserted employee data.
2. Deleted PostgreSQL pod.
3. StatefulSet recreated pod automatically.
4. Data remained available after pod recreation.

This demonstrates persistent storage functionality.

---

# Self-Healing Demonstration

Verification performed:

1. Deleted API pod manually.
2. Deployment automatically recreated the pod.
3. Service remained available.

Verification performed:

1. Deleted PostgreSQL pod manually.
2. StatefulSet automatically recreated the pod.
3. Existing data remained available.

---

# Rolling Update Demonstration

API deployment uses Kubernetes rolling update strategy.

Verification performed:

1. New application image version pushed.
2. Deployment image updated.
3. Pods replaced gradually.
4. Application remained available during deployment.

---

# Horizontal Pod Autoscaling (HPA)

Configuration:

- Minimum Replicas: 4
- Maximum Replicas: 10
- CPU Target Utilization: 50%

Verification performed:

1. Generated API traffic.
2. CPU utilization increased.
3. HPA increased replica count.
4. Replicas scaled back when load decreased.

---

# Configuration Management

## ConfigMap

Used for:

- Database Host
- Database Port
- Database Name

This allows configuration changes without modifying application code.

## Secret

Used for:

- Database Username
- Database Password

Sensitive information is separated from application configuration.

---

# Security Considerations

- Database credentials stored in Kubernetes Secrets.
- Database exposed only through ClusterIP Service.
- API communicates with database using Kubernetes Service DNS.
- No Pod IPs are used for service communication.

---

# Resource Configuration

## API Tier

CPU and memory requests and limits have been configured to prevent resource contention and improve scheduling efficiency.

Example benefits:

- Predictable resource usage
- Better cluster utilization
- Prevents noisy-neighbor issues

---

# FinOps Considerations

## Implemented Optimizations

### 1. Resource Requests and Limits

Configured CPU and memory requests/limits for API workloads.

### 2. Horizontal Pod Autoscaling

Scales pods only when required by workload demand.

### 3. Internal Database Access

Database is exposed only internally using ClusterIP, reducing unnecessary external infrastructure usage.

---

## Additional Cost Optimization Opportunities

### 1. Cluster Autoscaler

Automatically scale worker nodes based on workload demand.

### 2. Vertical Pod Autoscaler

Continuously right-size resource allocation.

### 3. Smaller Container Images

Reduce image transfer and storage costs.

---

# Demonstration Video

Video Link:

C:\Users\harshitbansal\OneDrive - Nagarro\Recordings

---

# Verification Commands

```bash
kubectl get all -n home-app

kubectl get ingress -n home-app

curl http://api.local/employees
```

---

# Result

Successfully implemented a production-style multi-tier Kubernetes application featuring:

- Dockerized application
- Kubernetes Deployment
- StatefulSet
- Persistent Storage
- ConfigMap
- Secrets
- Ingress
- Horizontal Pod Autoscaling
- Rolling Updates
- Self-Healing
- FinOps Optimizations
