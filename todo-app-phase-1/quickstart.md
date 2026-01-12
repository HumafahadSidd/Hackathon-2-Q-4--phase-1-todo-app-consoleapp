# Quickstart Guide: Evolution of Todo – Mastering Spec-Driven Development & Cloud-Native AI

**Date**: 2026-01-12
**Feature**: Evolution of Todo – Mastering Spec-Driven Development & Cloud-Native AI

## Phase I: In-Memory Python Console Application

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/your-org/todo-app-phase-1.git
   cd todo-app-phase-1
   ```

2. Navigate to the Phase I directory:
   ```bash
   cd phase-1-console
   ```

3. Install dependencies (if any are added later):
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
1. Execute the main application:
   ```bash
   python src/main.py
   ```

2. The application will start in console mode with a menu interface.

### Using the Application
1. **Add Task**: Select option 1 to add a new task
   - Enter task description
   - Optionally set priority (High/Medium/Low)
   - Optionally add tags (comma-separated)
   - Optionally set due date (YYYY-MM-DD format)
   - Optionally mark as recurring

2. **List Tasks**: Select option 2 to view all tasks
   - View all tasks with their details
   - Use filtering and sorting options

3. **Update Task**: Select option 3 to modify an existing task
   - Enter the task ID
   - Choose which property to update
   - Enter the new value

4. **Delete Task**: Select option 4 to remove a task
   - Enter the task ID
   - Confirm deletion

5. **Mark Complete/Incomplete**: Select option 5 to change task status
   - Enter the task ID
   - Select the desired status

6. **Search Tasks**: Select option 6 to find tasks by keyword
   - Enter search term
   - View matching tasks

7. **Filter Tasks**: Select option 7 to filter tasks by criteria
   - Choose filter type (status, priority, tags)
   - Enter filter value

8. **Sort Tasks**: Select option 8 to arrange tasks in order
   - Choose sort criteria (name, priority, due date)
   - Choose sort direction (ascending/descending)

## Phase II: Web Application with Persistence

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 13+
- Docker (optional, for containerized setup)

### Setup
1. Navigate to the Phase II directory:
   ```bash
   cd phase-2-web
   ```

2. Set up the backend:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. Configure the database connection in `config/settings.py`:
   ```python
   DATABASE_URL = "postgresql://username:password@localhost:5432/todo_db"
   ```

4. Run database migrations:
   ```bash
   python manage.py migrate
   ```

5. Set up the frontend:
   ```bash
   cd ../frontend
   npm install
   ```

6. Configure API endpoint in `src/config/api.js`:
   ```javascript
   const API_BASE_URL = 'http://localhost:8000';
   ```

### Running the Application
1. Start the backend server:
   ```bash
   cd backend
   python main.py
   ```

2. In a new terminal, start the frontend:
   ```bash
   cd frontend
   npm start
   ```

3. Access the application at `http://localhost:3000`

## Phase III: Cloud Deployment

### Prerequisites
- AWS CLI configured
- Docker installed
- Kubernetes cluster (EKS)

### Setup
1. Navigate to the Phase III directory:
   ```bash
   cd phase-3-cloud
   ```

2. Build Docker images:
   ```bash
   docker build -t todo-api:latest -f ./api/Dockerfile .
   docker build -t todo-worker:latest -f ./worker/Dockerfile .
   ```

3. Push images to ECR:
   ```bash
   aws ecr get-login-password --region us-west-2 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-west-2.amazonaws.com
   docker tag todo-api:latest <account-id>.dkr.ecr.us-west-2.amazonaws.com/todo-api:latest
   docker push <account-id>.dkr.ecr.us-west-2.amazonaws.com/todo-api:latest
   ```

### Deployment
1. Update Kubernetes manifests with your image URLs
2. Apply manifests to your EKS cluster:
   ```bash
   kubectl apply -f k8s-manifests/
   ```

## Phase IV: AI Integration

### Prerequisites
- OpenAI API key
- Redis for caching (optional but recommended)

### Configuration
1. Set up environment variables:
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   export REDIS_URL='redis://localhost:6379'
   ```

2. Update the AI service configuration in `config/ai_settings.py`:
   ```python
   OPENAI_MODEL = 'gpt-3.5-turbo'
   AI_FEATURE_ENABLED = True
   ```

## Phase V: Kubernetes Deployment

### Prerequisites
- Kubernetes cluster
- Helm 3+
- Prometheus and Grafana installed

### Deployment
1. Navigate to the Phase V directory:
   ```bash
   cd phase-5-kubernetes
   ```

2. Install the application using Helm:
   ```bash
   helm install todo-app ./helm-chart/
   ```

3. Monitor the deployment:
   ```bash
   kubectl get pods
   kubectl get services
   ```

4. Access monitoring dashboards:
   - Prometheus: `http://localhost:9090`
   - Grafana: `http://localhost:3000` (admin/admin)

### Scaling
1. Scale the application based on demand:
   ```bash
   kubectl scale deployment todo-api --replicas=3
   ```

2. Set up horizontal pod autoscaling:
   ```bash
   kubectl autoscale deployment todo-api --cpu-percent=70 --min=1 --max=10
   ```