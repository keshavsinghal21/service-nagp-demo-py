# Python FastAPI + PostgreSQL on AKS

## Overview

This project demonstrates of a Python FastAPI application and PostgreSQL database on Azure Kubernetes Service (AKS).

### Features

* FastAPI REST API
* PostgreSQL database
* Images pushed into ACR
* Database credentials stored in Kubernetes Secrets
* Database host, port etc stored in Kubernetes Configmap
* Database exposed only via ClusterIP Service
* Database data stored in Persistent storage using PVC
* Python app API exposed through LoadBalancer
* Configured Horizontal Pod Autoscaler (HPA) on python app deployment
* No credentials stored in source code
* Environment-variable based configuration

---
## Git Repo and Api end point

Git repo Url - https://github.com/keshavsinghal21/service-nagp-demo-py

Api urls -

GET endpoint: fetch all the records from database. (4.224.148.33 - Loadbalaner service IP)  

   ```
     http://4.224.148.33:8080/person
   ```

   GET endpoint: fetch records based on filter/query params  
   
   ```
     http://4.224.148.33:8080/person?name=Keshav
   ```

POST endpoint: create record in database, need to send below request body in this request
   
   ```
     http://4.224.148.33:8080/person/create
   ```

    Request Body(json):
    
        {
        "name": "Keshav",
        "city": "gurgaon",
        "age": 28,
        "technology": "Python"
        }
      


## K8 Manifest files Used

```text
   ── namespace.yaml
   ── db-secret.yaml
   ── db-pvc.yaml
   ── db-configmap.yaml
   ── db-service.yaml
   ── db-statefulset.yaml
   ── app-deployment.yaml
   ── app-service.yaml
   ── app-hpa.yaml
```
---

## Application code Structure 

```text
.
├── src
│   ├── main.py
│   │
│   ├── api
│   │   └── routes.py
│   │
│   ├── core
│   │   ├── config.py
│   │   ├── database.py
│   │   └── logging.py
│   │
│   ├── schemas
│   │   └── person_schema.py
│   │
│   ├── services
│   │   └── person_service.py
│   │
│   └
├── Dockerfile
├── pyproject.toml
├── requirement.txt
├── Readme.md
```
---

Used Tech below -

* Python 3.12+
* Postgresql DB
* Docker
* Azure CLI
* kubectl
* AKS Cluster
* Azure Container Registry (ACR)

---

## Database Schema

```sql
CREATE TABLE person_records (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(100),
    age INT,
    technology VARCHAR(100)
);
```

## ACR
pushed postgresql and python fastapi application image into ACR  
   * App Image - ngdemoacr.azurecr.io/service-nagp-demo-py:1.0.0
   * DB image - ngdemoacr.azurecr.io/psql/postgres:16   
      
    
    
